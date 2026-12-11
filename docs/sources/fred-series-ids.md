# FRED series that are easy to mix up

| | |
|---|---|
| **Where** | FRED |
| **Key needed** | For the API |
| **Released (New York time)** | Follows each source |
| **Lag** | Depends on the series |
| **Revised** | Yes |
| **History** | Depends on the series |
| **Reuse** | FRED's terms allow personal, non-commercial and educational use. Copyrighted series need the owner's permission for anything else |
| **Fallback** | Read the units on the series page |
| **Last checked** | 2026-12-11 |

## Traps

- `JTSQUL` is the **number** of people who quit, in thousands. `JTSQUR` is the quits **rate**.
- `CES0500000011` is average weekly **earnings**, in dollars. `AWHAETP` is average weekly **hours**.
- `WTREGEN` is a weekly **average**. `WDTGAL` is the **Wednesday** level of the same account.
- Both series in each pair have nearly the same title, and both load without an error. A check on the range of values catches it.

## Sources

- [JTSQUL](https://fred.stlouisfed.org/series/JTSQUL)
- [JTSQUR](https://fred.stlouisfed.org/series/JTSQUR)
- [CES0500000011](https://fred.stlouisfed.org/series/CES0500000011)
- [AWHAETP](https://fred.stlouisfed.org/series/AWHAETP)
