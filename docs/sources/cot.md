# CFTC Commitments of Traders

| | |
|---|---|
| **Where** | `https://publicreporting.cftc.gov/resource/6dca-aqww.json` (legacy futures only), or the files on cftc.gov |
| **Key needed** | No |
| **Released (New York time)** | 15:30, normally Friday |
| **Lag** | Three federal business days after the as-of date |
| **Revised** | Sometimes corrected, see CFTC's special announcements |
| **History** | Decades |
| **Reuse** | US government data |
| **Fallback** | CFTC's yearly zip files |
| **Last checked** | 2026-12-11 |

## Traps

- **The date on the row is not the release date.** A report dated Tuesday is public on Friday at 15:30. Joining on the report date gives a backtest three days of foresight.
- **Holidays follow the federal calendar, not the exchange one.** Veterans Day delays the report although markets are open. Good Friday does not, although they are closed.
- **A holiday on the Tuesday changes the report, not the release.** CFTC uses Monday's positions and still publishes on Friday. 2023-07-03 and 2025-11-10 are real report dates.
- **Shutdowns leave long gaps.** The report for 30 September 2025 came out on 19 November. The catch-up ran until late December. The 2018-19 shutdown and the ION incident of February 2023 did the same.
- **The schedule is about to change.** On 27 October 2026 CFTC said it will publish twice a week by the end of 2026: Monday's positions on Wednesday, Wednesday's on Friday. It gave no start date. This package refuses later dates until the schedule is known.

## In code

```python
from datetime import date, datetime
from releaselag import cot

cot.release_date(date(2026, 11, 10))                                    # 2026-11-16
cot.latest_report(datetime(2026, 12, 11, 15, 0, tzinfo=cot.NEW_YORK))   # 2026-12-01
```

## Sources

- [Release schedule](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm)
- [Special announcements](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm)
- [Twice-weekly reports, release 9316-26](https://www.cftc.gov/PressRoom/PressReleases/9316-26)
- [2019 catch-up, release 7864-19](https://www.cftc.gov/PressRoom/PressReleases/7864-19)
