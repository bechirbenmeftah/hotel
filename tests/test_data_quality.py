"""Tests de non-régression sur la copie Atelier Power BI. Exécuter avec Python et pandas."""
import os
import unittest
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "06_Notebooks" / "dataset" / "hotel_bookings.csv"
FIELDS = """hotel is_canceled lead_time arrival_date_year arrival_date_month
arrival_date_week_number arrival_date_day_of_month stays_in_weekend_nights
stays_in_week_nights adults children babies meal country market_segment
distribution_channel is_repeated_guest previous_cancellations
previous_bookings_not_canceled reserved_room_type assigned_room_type booking_changes
deposit_type agent company days_in_waiting_list customer_type adr
required_car_parking_spaces total_of_special_requests reservation_status
reservation_status_date""".split()
MONTHS = "January February March April May June July August September October November December".split()


class HotelQuality(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(os.getenv("HOTEL_CSV") or DEFAULT).expanduser()
        if not path.is_file():
            raise FileNotFoundError(f"CSV absent à {path}. Définir HOTEL_CSV ou consulter 02_Data/README.md.")
        cls.d = d = pd.read_csv(path, low_memory=False, keep_default_na=False,
                                na_values=["", "NULL", "NA"])
        if list(d.columns) != FIELDS:
            raise ValueError(f"Schéma ou ordre inattendu. En-tête lu : {list(d.columns)}")
        cls.arrival = pd.to_datetime(dict(
            year=d.arrival_date_year, month=d.arrival_date_month.map({m: i for i, m in enumerate(MONTHS, 1)}),
            day=d.arrival_date_day_of_month), errors="coerce")
        cls.booked = cls.arrival - pd.to_timedelta(d.lead_time, unit="D")
        cls.status = pd.to_datetime(d.reservation_status_date, format="%Y-%m-%d", errors="coerce")
        cls.no_guest = (d.adults + d.children + d.babies).eq(0)
        cls.no_night = (d.stays_in_week_nights + d.stays_in_weekend_nights).le(0)
        cls.eligible = ~(cls.no_guest | cls.no_night | (cls.status < cls.booked))

    def test_dimensions(self):
        self.assertEqual(self.d.shape, (119390, 32))

    def test_absences(self):
        counts = self.d.isna().sum()
        self.assertEqual(counts[counts > 0].to_dict(),
                         dict(children=4, country=488, agent=16340, company=112593))

    def test_modalites_indefinies(self):
        for key, count in dict(meal=1169, market_segment=2, distribution_channel=5).items():
            with self.subTest(champ=key):
                self.assertEqual(self.d[key].eq("Undefined").sum(), count)

    def test_domaines(self):
        for key in ["is_canceled", "is_repeated_guest"]:
            self.assertEqual(set(self.d[key]), {0, 1})
        for key in ["lead_time", "adults", "children", "babies", "stays_in_week_nights",
                    "stays_in_weekend_nights", "previous_cancellations",
                    "previous_bookings_not_canceled", "booking_changes",
                    "days_in_waiting_list", "required_car_parking_spaces", "total_of_special_requests"]:
            with self.subTest(champ=key):
                x = self.d[key].dropna()
                self.assertTrue(((x >= 0) & (x % 1 == 0)).all())

    def test_statut_et_cible(self):
        mapping = {"Check-Out": 0, "Canceled": 1, "No-Show": 1}
        expected = self.d.reservation_status.map(mapping)
        bad = self.d.index[expected.ne(self.d.is_canceled)]
        self.assertEqual(len(bad), 0, f"Indices incohérents : {bad[:5].tolist()}")
        self.assertEqual(self.d.reservation_status.value_counts().to_dict(),
                         {"Check-Out": 75166, "Canceled": 43017, "No-Show": 1207})

    def test_dates(self):
        self.assertFalse(self.arrival.isna().any() or self.status.isna().any())
        self.assertEqual(self.arrival.min(), pd.Timestamp("2015-07-01"))
        self.assertEqual(self.arrival.max(), pd.Timestamp("2017-08-31"))
        self.assertTrue((self.status >= self.booked).all())

    def test_repetitions(self):
        repeated = self.d.duplicated()
        self.assertEqual(repeated.sum(), 31994)
        self.assertEqual(self.d.loc[~repeated, "is_canceled"].sum(), 24025)

    def test_tarifs(self):
        x = self.d.adr
        self.assertEqual((x.lt(0).sum(), x.eq(0).sum(), x.gt(x.quantile(.999)).sum()), (1, 1959, 120))
        self.assertAlmostEqual(x.min(), -6.38)
        self.assertEqual(x.max(), 5400)

    def test_perimetre(self):
        self.assertEqual((self.no_guest.sum(), self.no_night.sum(),
                          (self.no_guest & self.no_night).sum()), (180, 715, 70))
        self.assertEqual(self.eligible.sum(), 118565)
        x = self.d.loc[self.eligible, "lead_time"]
        self.assertEqual((x.le(60).sum(), x.between(61, 180).sum(), x.gt(180).sum()),
                         (54990, 38925, 24650))

    def test_hotel(self):
        g = self.d.groupby("hotel").is_canceled
        self.assertEqual(g.size().to_dict(), {"City Hotel": 79330, "Resort Hotel": 40060})
        self.assertEqual(g.sum().to_dict(), {"City Hotel": 33102, "Resort Hotel": 11122})

    def test_segments(self):
        d = self.d
        for mask, n, cases in [(d.market_segment.eq("Online TA"), 56477, 20739),
                               (d.market_segment.eq("Groups"), 19811, 12097),
                               (d.is_repeated_guest.eq(1), 3810, 552),
                               (d.lead_time.le(7), 19746, 1902),
                               (d.lead_time.gt(180), 24692, 14077)]:
            with self.subTest(effectif=n):
                self.assertEqual((mask.sum(), d.loc[mask, "is_canceled"].sum()), (n, cases))

    def test_cohortes(self):
        for lo, hi, start, end, n, cases in [
                (0, 60, "2017-05-01", "2017-07-01", 3659, 959),
                (61, 180, "2017-01-01", "2017-03-01", 6193, 2727)]:
            with self.subTest(delai=lo):
                mask = (self.eligible & self.d.lead_time.between(lo, hi)
                        & self.booked.between(start, end, inclusive="left"))
                self.assertEqual((mask.sum(), self.d.loc[mask, "is_canceled"].sum()), (n, cases))


if __name__ == "__main__":
    unittest.main(verbosity=2)
