# Fed balance sheet, Treasury account and reverse repo

| | |
|---|---|
| **Where** | FRED `WALCL`, `WDTGAL` or `WTREGEN`, and `RRPONTSYD`. First published in the Fed's H.4.1 release |
| **Key needed** | For the API |
| **Released (New York time)** | H.4.1: Thursday, generally 16:30 |
| **Lag** | One day for the weekly series |
| **Revised** | Rarely |
| **History** | Weekly series from 2002 |
| **Reuse** | FRED's terms allow personal, non-commercial and educational use. Copyrighted series need the owner's permission for anything else |
| **Fallback** | The H.4.1 release itself |
| **Last checked** | 2026-12-11 |

## Traps

- **The units differ.** `WALCL`, `WDTGAL` and `WTREGEN` are in millions of dollars, `RRPONTSYD` in billions. Subtract them as they come and reverse repo disappears from the sum.
- **There are two Treasury account series.** `WTREGEN` is the average of the week, `WDTGAL` the Wednesday level. For 9 December 2026 they were 867,519 and 823,025. `WALCL` is a Wednesday level, so `WDTGAL` is the one that matches.
- **It is a weekly number.** Reverse repo is daily, the rest is not. A daily net liquidity line is mostly one moving part.
- **Rows are dated Wednesday and published Thursday.** The release moves to the next business day around holidays.

## Sources

- [H.4.1](https://www.federalreserve.gov/releases/h41/)
- [WALCL](https://fred.stlouisfed.org/series/WALCL)
- [WTREGEN](https://fred.stlouisfed.org/series/WTREGEN)
- [WDTGAL](https://fred.stlouisfed.org/series/WDTGAL)
- [RRPONTSYD](https://fred.stlouisfed.org/series/RRPONTSYD)
