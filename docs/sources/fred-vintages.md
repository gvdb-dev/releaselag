# FRED vintages and observation dates

| | |
|---|---|
| **Where** | The same API with `realtime_start` and `realtime_end` (this is ALFRED) |
| **Key needed** | Yes, free |
| **Released (New York time)** | Follows each source |
| **Lag** | See the traps |
| **Revised** | That is the point of it |
| **History** | Depends on the series |
| **Reuse** | FRED's terms allow personal, non-commercial and educational use. Copyrighted series need the owner's permission for anything else |
| **Fallback** | None |
| **Last checked** | 2026-12-11 |

## Traps

- **The default answer is today's version of the past.** Without a real-time period, FRED returns revised values. Payrolls for a month in 2022 are not the number traders saw.
- **The observation date is the period, not the release.** CPI for November 2026 is dated 2026-11-01 and came out on 10 December.
- **A 30-day lookback misses monthly data.** The newest monthly value is often more than 40 days old by its date. Use at least four months for monthly series and nine for quarterly ones.

## In code

```python
params = {
    "series_id": "PAYEMS",
    "realtime_start": "2022-06-15",   # what was known on this day
    "realtime_end": "2022-06-15",
    "observation_end": "2022-06-15",
    "api_key": KEY,
    "file_type": "json",
}
```

## Sources

- [Real-time periods](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html)
