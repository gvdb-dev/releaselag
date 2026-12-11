# Cboe VIX history

| | |
|---|---|
| **Where** | `https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv` |
| **Key needed** | No |
| **Released (New York time)** | After the close |
| **Lag** | Same day or next morning |
| **Revised** | Not normally |
| **History** | Daily from 1990 |
| **Reuse** | Cboe's terms allow one copy for personal, non-commercial use |
| **Fallback** | FRED `VIXCLS` (close only) |
| **Last checked** | 2026-12-11 |

## Traps

- **There are rows for days the stock market was closed**, such as 4 July 2025 and Labor Day 2026. Join on a trading calendar, or returns and rolling windows drift by a day.
- **Early rows are closes only.** The first ones repeat the close as open, high and low.
- **Dates are month first**, as in `12/09/2026`.
- The same address works for other indices, such as `VVIX` and `VIX9D`. Some of those files hold only a close.

## Sources

- [VIX historical data](https://www.cboe.com/tradable_products/vix/vix_historical_data)
- [Cboe terms](https://www.cboe.com/terms)
