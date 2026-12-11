# FINRA short interest

| | |
|---|---|
| **Where** | `https://api.finra.org/data/group/otcMarket/name/consolidatedShortInterest`, or files on finra.org |
| **Key needed** | No, for small requests |
| **Released (New York time)** | Day published in advance, hour not stated |
| **Lag** | Seven exchange business days after settlement: 9 to 12 calendar days, or more around closures |
| **Revised** | A revision flag is part of the data |
| **History** | Check the dataset for the symbols you need |
| **Reuse** | See FINRA's terms |
| **Fallback** | Vendors that resell it, usually a day later |
| **Last checked** | 2026-12-11 |

## Traps

- **A fixed lag in calendar days is wrong.** Eleven days looks safe, but nine settlements in 2026 and 2027 take twelve or more.
- **These holidays follow the exchanges, not the federal calendar.** It is the opposite of COT.
- **Settlement dates move.** They are the 15th and the last day of the month, or the business day before.
- **FINRA's own table has slips.** The schedule for 2025 gives the wrong weekday for a publication date. The dates are right.

## In code

```python
from datetime import date
from releaselag import finra

finra.short_interest_publication_date(date(2026, 12, 31))   # 2027-01-12
finra.latest_short_interest(date(2027, 1, 12))              # 2026-12-15, counted from the day after
```

## Sources

- [Short interest reporting and schedule](https://www.finra.org/filing-reporting/regulatory-filing-systems/short-interest)
