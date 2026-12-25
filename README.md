# releaselag

When was this US macro number actually public?

Most free macro data is dated by the period it describes, not by the day it came out. Join on that date and your backtest knows things early. `releaselag` gives you the real release dates, and a guide to what goes wrong with each source.

```bash
pip install git+https://github.com/gvdb-dev/releaselag
```

```python
from datetime import date, datetime
from releaselag import cot, finra

cot.release_date(date(2026, 11, 10))                                    # 2026-11-16, moved by Veterans Day
cot.latest_report(datetime(2026, 12, 11, 15, 0, tzinfo=cot.NEW_YORK))   # 2026-12-01, the new one is out at 15:30
finra.short_interest_publication_date(date(2026, 12, 31))               # 2027-01-12
```

No data downloads, no API keys, and no dependencies (on Windows it installs `tzdata`).

## The guide

Each page says where to get the data, when it is released, what the licence allows, what goes wrong and what to use instead. Dates, units, limits and terms were checked with the publishers on 11 December 2026. The practical tips come from running these feeds every day.

| Source | The one thing to know |
|---|---|
| [CFTC Commitments of Traders](docs/sources/cot.md) | Public three federal business days after its date, and weeks late after a shutdown. Going twice weekly |
| [FINRA short interest](docs/sources/finra-short-interest.md) | Seven exchange business days after settlement. A fixed 11-day lag looks ahead |
| [FINRA margin debt](docs/sources/finra-margin-debt.md) | Labelled by month, published weeks later |
| [Treasury auctions](docs/sources/treasury-auctions.md) | The Fiscal Data copy stopped in October 2026 and still answers 200 |
| [ICE BofA spreads on FRED](docs/sources/ice-bofa-spreads.md) | Only three years of history since April 2026 |
| [Fed balance sheet, Treasury account, reverse repo](docs/sources/net-liquidity.md) | Two are in millions, one is in billions |
| [ISM PMI](docs/sources/ism-pmi.md) | No longer on FRED |
| [The FRED API](docs/sources/fred-api.md) | 120 requests a minute, and failures that look like success |
| [FRED vintages](docs/sources/fred-vintages.md) | The default is today's revised version of the past |
| [FRED series that are easy to mix up](docs/sources/fred-series-ids.md) | Quits level or quits rate, earnings or hours |
| [Cboe VIX](docs/sources/cboe-vix.md) | Has rows for market holidays |
| [Cboe SKEW](docs/sources/cboe-skew.md) | Free, current and hard to find |
| [NAAIM exposure](docs/sources/naaim.md) | Three months behind unless you subscribe |
| [CNN Fear and Greed](docs/sources/cnn-fear-greed.md) | Refuses scripts |
| [Release times](docs/sources/release-clock.md) | Official times for 24 US releases |

## The module

| Module | What it does |
|---|---|
| `cot` | Report dates, release dates, and the newest report that was public at a given moment. 2017 to 2026 |
| `finra` | The same for short interest (2020 to 2027) and a safe estimate for margin debt |
| `clock` | Official New York release times, and correcting vendor calendars that drift |
| `holidays` | Federal and exchange holidays, which are not the same |

Two rules run through it:

- **Never early.** Where a date is not certain, the answer is late on purpose and the documentation says so.
- **No guessing.** A date outside the checked range, or one that is not a report date, raises `UnsupportedDate`.

## How it was checked

The tests compare the COT rule with CFTC's release schedules for 2017 to 2026 and with the date of every report CFTC published in that time. Short interest is compared with 128 settlement dates from FINRA's own schedules. The late reports of the 2025 shutdown and the 2023 ION incident use CFTC's published dates. For the 2018-19 shutdown CFTC gave the pattern, not the dates, so those are worked out from it.

## Related

- [polygon-flatfiles](https://github.com/gvdb-dev/polygon-flatfiles): Polygon flat files to Parquet
- [gexkit](https://github.com/gvdb-dev/gexkit): options gamma exposure and levels
- [MarketBell](https://gvdb.dev/apps/marketbell/): a free Mac menu bar app that counts down to each market's open and close

More open source from gvdb: [gvdb.dev/open-source](https://gvdb.dev/open-source/).

## Corrections

Sources change. If something here is out of date, open an issue with a link to the publisher's page.

This is a tool for working with data, not investment advice. It is not connected to any of the publishers.

## Licence

Apache 2.0. If you redistribute it, keep the [NOTICE](NOTICE) file.
