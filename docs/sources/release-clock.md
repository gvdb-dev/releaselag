# Release times of US economic data

| | |
|---|---|
| **Where** | The calendars of BLS, BEA, Census, the Federal Reserve and the private publishers |
| **Key needed** | No |
| **Released (New York time)** | 08:15 to 14:00, see the table below |
| **Lag** | None |
| **Revised** | Dates move, most of all after a shutdown |
| **History** | Not needed |
| **Reuse** | Facts about dates and times |
| **Fallback** | The agency's own calendar, never a copy |
| **Last checked** | 2026-12-11 |

| Time | Releases |
|---|---|
| 08:15 | ADP employment |
| 08:30 | CPI, PPI, nonfarm payrolls, employment cost index, import and export prices, jobless claims, GDP, PCE, retail sales, durable goods, housing starts, trade balance |
| 09:15 | Industrial production |
| 10:00 | ISM manufacturing and services, JOLTS, new, existing and pending home sales, consumer confidence, Michigan sentiment |
| 14:00 | FOMC statement and minutes |

## Traps

- **Vendor calendars drift.** Times 30 or 60 minutes out are common, mostly in the weeks around a clock change. Correct them to the official time.
- **Do not correct too much.** The annual revision of industrial production comes out at noon, not 09:15. `clock.snap` leaves anything more than 90 minutes away alone.
- **ISM writes "EST" all year.** It means New York time.

## In code

```python
from datetime import datetime, timezone
from releaselag import clock

clock.release_time("jolts")                                                          # 10:00
clock.snap("ism_manufacturing", datetime(2026, 11, 2, 14, 0, tzinfo=timezone.utc))   # 10:00 New York, not 09:00
```

## Sources

- [BLS](https://www.bls.gov/schedule/news_release/current_year.asp)
- [BEA](https://www.bea.gov/news/schedule)
- [Census](https://www.census.gov/economic-indicators/calendar-listview.html)
- [Federal Reserve G.17](https://www.federalreserve.gov/releases/g17/)
- [FOMC](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm)
- [Jobless claims](https://www.dol.gov/ui/data.pdf)
- [ISM](https://www.ismworld.org/supply-management-news-and-reports/reports/rob-report-calendar/)
- [Conference Board](https://www.conference-board.org/topics/consumer-confidence)
- [University of Michigan](https://www.sca.isr.umich.edu/)
- [NAR](https://www.nar.realtor/newsroom/nar-statistical-news-release-schedule)
- [ADP](https://adpemploymentreport.com/)
