# CFTC Commitments of Traders

| | |
|---|---|
| **Where** | `https://publicreporting.cftc.gov/resource/6dca-aqww.json` (legacy futures only), or the files on cftc.gov |
| **Key needed** | No |
| **Released (New York time)** | 15:30, normally Wednesday and Friday |
| **Lag** | Two federal business days after the as-of date. Three until the report of 8 December 2026 |
| **Revised** | Sometimes corrected, see CFTC's special announcements |
| **History** | Decades |
| **Reuse** | US government data |
| **Fallback** | CFTC's yearly zip files |
| **Last checked** | 2026-12-25 |

## Traps

- **The date on the row is not the release date.** A report dated Monday is public on Wednesday at 15:30. Joining on the report date gives a backtest two days of foresight, or three for the older weekly reports.
- **Holidays follow the federal calendar, not the exchange one.** Veterans Day delays the report although markets are open. Good Friday does not, although they are closed.
- **A holiday on the Tuesday changed the weekly report, not its release.** CFTC used Monday's positions and still published on Friday. 2023-07-03 and 2025-11-10 are real report dates.
- **Shutdowns leave long gaps.** The report for 30 September 2025 came out on 19 November. The catch-up ran until late December. The 2018-19 shutdown and the ION incident of February 2023 did the same.
- **It became twice a week in December 2026.** The last Tuesday report is 8 December. From 14 December, Monday's positions come out on Wednesday and Wednesday's on Friday. A series that crosses that date changes its spacing, so "four reports ago" is no longer four weeks.
- **Weeks with a Monday holiday are not settled.** CFTC lists a release on the Wednesday but does not say which day's positions it holds. This package leaves that report out and gives the one before it until Friday. The first is 18 January 2027.
- **One release date is a guess on the late side.** The report for 23 December 2026 should come out on the 28th, but CFTC's page does not list that day, so this package says the 30th.

## In code

```python
from datetime import date, datetime
from releaselag import cot

cot.release_date(date(2026, 11, 10))                                    # 2026-11-16
cot.release_date(date(2027, 1, 6))                                      # 2027-01-08
cot.latest_report(datetime(2026, 12, 11, 15, 0, tzinfo=cot.NEW_YORK))   # 2026-12-01
```

## Sources

- [Release schedule](https://www.cftc.gov/MarketReports/CommitmentsofTraders/ReleaseSchedule/index.htm)
- [Special announcements](https://www.cftc.gov/MarketReports/CommitmentsofTraders/HistoricalSpecialAnnouncements/index.htm)
- [Twice-weekly reports, release 9316-26](https://www.cftc.gov/PressRoom/PressReleases/9316-26)
- [2019 catch-up, release 7864-19](https://www.cftc.gov/PressRoom/PressReleases/7864-19)
