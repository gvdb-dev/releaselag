# FINRA margin debt

| | |
|---|---|
| **Where** | Table and Excel file on finra.org |
| **Key needed** | No |
| **Released (New York time)** | No fixed date. FINRA says "generally" the third week of the next month |
| **Lag** | About two to four weeks after the month ends |
| **Revised** | FINRA notes that firms have changed how they work out the balances |
| **History** | See the Excel file |
| **Reuse** | See FINRA's terms. FINRA offers no data feed |
| **Fallback** | None that is free |
| **Last checked** | 2026-12-11 |

## Traps

- **Rows are labelled by month.** If your table stores them as the first of the month, a join on that date sees the figure six to seven weeks early.
- **The third week is a habit, not a promise.** November 2026 was already up on 11 December. The package uses the 25th of the next month, which is late on purpose.

## In code

```python
from datetime import date
from releaselag import finra

finra.latest_margin_month(date(2026, 8, 24))   # (2026, 6)
```

## Sources

- [Margin statistics](https://www.finra.org/rules-guidance/key-topics/margin-accounts/margin-statistics)
