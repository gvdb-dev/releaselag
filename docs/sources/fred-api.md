# The FRED API

| | |
|---|---|
| **Where** | `https://api.stlouisfed.org/fred/series/observations` |
| **Key needed** | Yes, free |
| **Released (New York time)** | Follows each source |
| **Lag** | Depends on the series |
| **Revised** | See [FRED vintages](fred-vintages.md) |
| **History** | Depends on the series |
| **Reuse** | FRED's terms allow personal, non-commercial and educational use. Copyrighted series need the owner's permission for anything else |
| **Fallback** | The agency that publishes the series |
| **Last checked** | 2026-12-11 |

## Traps

- **120 requests a minute.** Beyond that you get HTTP 429, and FRED says ignoring it can lead to a temporary block. Starting 50 series at once, for several dates, reaches the limit quickly.
- **A short back-off does not help.** Wait out the minute, and pause every request, not only the one that failed.
- **Check how many series you got.** A job that skips failed series can finish without an error and store almost nothing.

## Sources

- [API errors and limits](https://fred.stlouisfed.org/docs/api/fred/errors.html)
- [Terms of use](https://fred.stlouisfed.org/legal/)
