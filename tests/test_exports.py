"""Vérification des sorties du notebook après son exécution."""
from pathlib import Path
import unittest
import numpy as np
import pandas as pd

EXPORT = Path(__file__).resolve().parents[1] / "06_Notebooks" / "powerbi"


class ExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if not (EXPORT / "History.csv").exists():
            raise FileNotFoundError("Exécuter python 06_Notebooks/executer.py avant ces tests.")
        cls.history = pd.read_csv(EXPORT / "History.csv", low_memory=False).set_index(
            "booking_id", verify_integrity=True)
        cls.short = pd.read_csv(EXPORT / "Scores.csv")
        cls.long = pd.read_csv(EXPORT / "ScoresLong.csv")

    def test_history(self):
        h = self.history
        self.assertEqual(len(h), 119390)
        self.assertEqual((h.cancel_only.sum(), h.no_show.sum()), (43017, 1207))
        self.assertTrue((h.cancel_only + h.no_show == h.is_canceled).all())

    def test_links(self):
        self.assertTrue(set(self.short.booking_id).isdisjoint(self.long.booking_id))
        for d, lo, hi in [(self.short, 0, 60), (self.long, 61, 180)]:
            self.assertTrue(d.booking_id.is_unique)
            h = self.history.loc[d.booking_id].reset_index()
            self.assertTrue(h.lead_time.between(lo, hi).all())
            for key in ["hotel", "booked", "is_canceled"]:
                self.assertTrue(d[key].equals(h[key]), key)

    def test_daily_ranking(self):
        for d in (self.short, self.long):
            self.assertTrue(d.risk.between(0, 1).all())
            groups = d.groupby("booked")
            self.assertTrue((d.daily_rank == groups.cumcount() + 1).all())
            self.assertTrue(groups.risk.diff().dropna().le(0).all())
            limit = np.ceil(.20 * groups.risk.transform("size"))
            self.assertTrue(d.contact.isin([0, 1]).all())
            self.assertTrue(d.contact.eq((d.daily_rank <= limit).astype(int)).all())

    def test_metrics(self):
        for d, file, counts in [(self.short, "TestMetrics", (3659, 755, 959, 345)),
                                (self.long, "LongMetrics", (6193, 1265, 2727, 808))]:
            tp = (d.contact * d.is_canceled).sum()
            self.assertEqual((len(d), d.contact.sum(), d.is_canceled.sum(), tp), counts)
            metrics = pd.read_csv(EXPORT / (file + ".csv"))
            r = metrics.iloc[0]
            self.assertAlmostEqual(r.precision, tp / d.contact.sum())
            self.assertAlmostEqual(r.recall, tp / d.is_canceled.sum())
            self.assertAlmostEqual(r.brier, ((d.risk - d.is_canceled) ** 2).mean())
            self.assertLess(r.brier, metrics.iloc[1].brier)
            self.assertGreater(r.precision, metrics.iloc[1].precision)

    def test_capacity(self):
        d = pd.read_csv(EXPORT / "Capacity.csv")
        np.testing.assert_allclose(d.capacity, [.1, .2, .3, .4, .5])
        self.assertTrue(d.recall.is_monotonic_increasing)
        self.assertTrue(d.precision.between(0, 1).all())


if __name__ == "__main__":
    unittest.main(verbosity=2)
