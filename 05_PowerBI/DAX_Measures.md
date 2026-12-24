# Mesures DAX d’Atelier Power BI

Les codes correspondent au catalogue des KPI. Le modèle héberge les mesures dans History.

## K01 — Total Bookings

```dax
Total Bookings =
COUNTROWS('History')
```

## K02 — Cancellations

```dax
Cancellations =
SUM('History'[cancel_only])
```

## K03 — No-Shows

```dax
No-Shows =
SUM('History'[no_show])
```

## K04 — Completed Stays

```dax
Completed Stays =
[Total Bookings] - [Total Cancellations and No-Shows]
```

## K05 — Combined Cancellation Rate

```dax
Combined Cancellation Rate =
DIVIDE(
    [Total Cancellations and No-Shows],
    [Total Bookings],
    0
)
```

## K06 — Cancellation Rate

```dax
Cancellation Rate =
DIVIDE(
    [Cancellations],
    [Total Bookings],
    0
)
```

## K07 — No-Show Rate

```dax
No-Show Rate =
DIVIDE(
    [No-Shows],
    [Total Bookings],
    0
)
```

## K08 — Arrival Period

```dax
Arrival Period =
VAR StartDate = MIN('History'[arrival])
VAR EndDate = MAX('History'[arrival])

RETURN
IF(
    ISBLANK(StartDate),
    BLANK(),
    FORMAT(StartDate, "MMM yyyy", "en-US")
    & " – " &
    FORMAT(EndDate, "MMM yyyy", "en-US")
)
```

## K09 — Total Cancellations and No-Shows

```dax
Total Cancellations and No-Shows =
SUM('History'[is_canceled])
```

## K10 — Online Agency Cancellation Share

```dax
Online Agency Cancellation Share =
DIVIDE(CALCULATE([Total Cancellations and No-Shows], KEEPFILTERS('History'[market_segment] = "Online TA")), [Total Cancellations and No-Shows])
```

## K11 — New Guest Cancellation Rate

```dax
New Guest Cancellation Rate =
CALCULATE(DIVIDE([Total Cancellations and No-Shows], [Total Bookings]), KEEPFILTERS('History'[is_repeated_guest] = 0))
```

## K12 — Returning Guest Cancellation Rate

```dax
Returning Guest Cancellation Rate =
CALCULATE(DIVIDE([Total Cancellations and No-Shows], [Total Bookings]), KEEPFILTERS('History'[is_repeated_guest] = 1))
```

## K13 — Loyalty Gap

```dax
Loyalty Gap =
VAR A = [New Guest Cancellation Rate]
VAR B = [Returning Guest Cancellation Rate]
RETURN IF(ISBLANK(A) || ISBLANK(B), BLANK(), ABS(A - B) * 100)
```

## K14 — Scored Bookings

```dax
Scored Bookings =
COUNT('Scores'[booking_id]) + COUNT('ScoresLong'[booking_id])
```

## K15 — Flagged Bookings

```dax
Flagged Bookings =
SUM('Scores'[contact]) + SUM('ScoresLong'[contact])
```

## K16 — Detected Cases

```dax
Detected Cases =
SUMX('Scores', 'Scores'[contact] * 'Scores'[is_canceled]) + SUMX('ScoresLong', 'ScoresLong'[contact] * 'ScoresLong'[is_canceled])
```

## K17 — Actual Cases

```dax
Actual Cases =
SUM('Scores'[is_canceled]) + SUM('ScoresLong'[is_canceled])
```

## K18 — False Alerts

```dax
False Alerts =
[Flagged Bookings] - [Detected Cases]
```

## K19 — Missed Cases

```dax
Missed Cases =
[Actual Cases] - [Detected Cases]
```

## K20 — Alert Precision

```dax
Alert Precision =
DIVIDE([Detected Cases], [Flagged Bookings])
```

## K21 — Alert Recall

```dax
Alert Recall =
DIVIDE([Detected Cases], [Actual Cases])
```

## K22 — Queue Date Key

```dax
Queue Date Key =
VAR ShortDay = CALCULATE(MIN('Scores'[booked]), ALLSELECTED('History'), 'Scores'[contact] = 1)
VAR LongDay = CALCULATE(MIN('ScoresLong'[booked]), ALLSELECTED('History'), 'ScoresLong'[contact] = 1)
RETURN INT(COALESCE(ShortDay, LongDay))
```

## K23 — Queue Caption

```dax
Queue Caption =
VAR D = [Queue Date Key]
RETURN IF(ISBLANK(D), "Aucune alerte pour cette sélection", FORMAT(CONVERT(D, DATETIME), "dd mmmm yyyy", "fr-FR") & IF(MONTH(CONVERT(D, DATETIME)) < 3, "   •   61–180 jours", "   •   0–60 jours"))
```

## K24 — Queue Rank

```dax
Queue Rank =
VAR DayKey = [Queue Date Key]
RETURN IF([Flagged Bookings] = 1 && INT(SELECTEDVALUE('History'[booked])) = DayKey, COALESCE(MAX('Scores'[daily_rank]), MAX('ScoresLong'[daily_rank])))
```

## K25 — Queue Risk

```dax
Queue Risk =
VAR RawScore = COALESCE(SELECTEDVALUE('Scores'[risk]), SELECTEDVALUE('ScoresLong'[risk]))
VAR FractionDigits = MID(RawScore, 3, 14)
RETURN IF(NOT ISBLANK([Queue Rank]) && NOT ISBLANK(RawScore), DIVIDE(VALUE(FractionDigits), POWER(10, LEN(FractionDigits))))
```

