# ICE BofA credit spreads on FRED

| | |
|---|---|
| **Where** | FRED series such as `BAMLH0A0HYM2` (US high yield) and `BAMLC0A0CM` (US corporate) |
| **Key needed** | For the API |
| **Released (New York time)** | The next morning |
| **Lag** | One business day |
| **Revised** | No revisions expected for a market close |
| **History** | **Three years only** |
| **Reuse** | Owned by ICE Data Indices. FRED says to ask the owner before anything beyond personal use |
| **Fallback** | ICE, paid |
| **Last checked** | 2026-12-11 |

## Traps

- **The long history is gone.** Since April 2026 FRED serves only the last three years. On 11 December 2026 the high yield series began on 2023-12-11. Code that asks for 2008 gets a shorter series, not an error.
- **The window rolls.** If you need the history, store each day as it comes, and do not let a rebuild overwrite old rows with nothing.
- **A same-day join looks ahead.** The spread for a session appears on FRED the next day.

## Sources

- [BAMLH0A0HYM2 and its notes](https://fred.stlouisfed.org/series/BAMLH0A0HYM2)
- [FRED terms of use](https://fred.stlouisfed.org/legal/)
