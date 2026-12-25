"""CFTC Commitments of Traders: when each report became public.

Until 8 December 2026 there was one report a week. It holds positions as of a Tuesday and came out at 15:30 New
York time, three federal business days later. That is normally the Friday. When the Tuesday itself is a federal
holiday, CFTC used Monday's positions and still published on Friday.

Since 14 December 2026 there are two: Monday's positions come out on Wednesday and Wednesday's on Friday, two
federal business days later, still at 15:30.

Checked against CFTC's yearly release schedules for 2017 to 2027 and the dates of every report up to
21 December 2026. CFTC calls the 2027 schedule tentative.

When the Monday is a federal holiday, CFTC lists a release on the Wednesday but does not say which day's positions
it holds. Those reports are left out, so for two days `latest_report` gives the one before.
"""
from bisect import bisect_right
from collections.abc import Iterator
from datetime import date, datetime, time, timedelta
from functools import lru_cache
from zoneinfo import ZoneInfo

from . import UnsupportedDate
from .holidays import FEDERAL_CLOSURES, add_business_days, federal_holidays

NEW_YORK = ZoneInfo("America/New_York")
RELEASE_TIME = time(15, 30)
FIRST_REPORT = date(2016, 12, 27)
LAST_REPORT = date(2027, 12, 27)
TWICE_WEEKLY_FROM = date(2026, 12, 14)

# Reports held back by something other than a holiday, with the date CFTC gave for each.
IRREGULAR_RELEASES = {
    # Shutdown of 22 December 2018 to 25 January 2019. CFTC restarted on 1 February and said it would then publish
    # one report each Tuesday and Friday until it caught up (release 7864-19). It did not list the dates.
    date(2018, 12, 24): date(2019, 2, 1),
    date(2018, 12, 31): date(2019, 2, 5),
    date(2019, 1, 8): date(2019, 2, 8),
    date(2019, 1, 15): date(2019, 2, 12),
    date(2019, 1, 22): date(2019, 2, 15),
    date(2019, 1, 29): date(2019, 2, 19),
    date(2019, 2, 5): date(2019, 2, 22),
    date(2019, 2, 12): date(2019, 2, 26),
    date(2019, 2, 19): date(2019, 3, 1),
    date(2019, 2, 26): date(2019, 3, 5),
    date(2019, 3, 5): date(2019, 3, 8),
    # ION incident, from CFTC's announcements of February and March 2023.
    date(2023, 1, 31): date(2023, 2, 24),
    date(2023, 2, 7): date(2023, 3, 3),
    date(2023, 2, 14): date(2023, 3, 8),
    date(2023, 2, 21): date(2023, 3, 10),
    date(2023, 2, 28): date(2023, 3, 14),
    date(2023, 3, 7): date(2023, 3, 16),
    date(2023, 3, 14): date(2023, 3, 21),
    # Shutdown of 1 October to 12 November 2025, from CFTC's catch-up table of 9 December 2025.
    date(2025, 9, 30): date(2025, 11, 19),
    date(2025, 10, 7): date(2025, 11, 21),
    date(2025, 10, 14): date(2025, 11, 25),
    date(2025, 10, 21): date(2025, 12, 2),
    date(2025, 10, 28): date(2025, 12, 5),
    date(2025, 11, 4): date(2025, 12, 9),
    date(2025, 11, 10): date(2025, 12, 10),
    date(2025, 11, 18): date(2025, 12, 12),
    date(2025, 11, 25): date(2025, 12, 15),
    date(2025, 12, 2): date(2025, 12, 17),
    date(2025, 12, 9): date(2025, 12, 19),
    date(2025, 12, 16): date(2025, 12, 23),
    # Two business days later is 28 December, which CFTC's page does not list. This is the next date it does list.
    date(2026, 12, 23): date(2026, 12, 30),
}

# Weeks CFTC used Monday's positions although the Tuesday was a working day.
_MONDAY_REPORTS = frozenset({date(2020, 12, 21)})


def _report_of_week(tuesday: date) -> date:
    monday = tuesday - timedelta(days=1)
    return monday if tuesday in federal_holidays(tuesday.year) or monday in _MONDAY_REPORTS else tuesday


@lru_cache(maxsize=None)
def _reports() -> tuple[date, ...]:
    """Every known report, oldest first."""
    reports = []
    tuesday = FIRST_REPORT
    while tuesday < TWICE_WEEKLY_FROM:
        reports.append(_report_of_week(tuesday))
        tuesday += timedelta(days=7)
    monday = TWICE_WEEKLY_FROM
    while monday <= LAST_REPORT:
        reports += [day for day in (monday, monday + timedelta(days=2))
                    if day <= LAST_REPORT and day not in federal_holidays(day.year)]
        monday += timedelta(days=7)
    return tuple(reports)


@lru_cache(maxsize=None)
def _releases() -> tuple[datetime, ...]:
    """When each of `_reports()` came out. Never goes backwards."""
    return tuple(release_datetime(report) for report in _reports())


def report_dates(start: date, end: date) -> Iterator[date]:
    """The as-of dates of the reports between `start` and `end`, both included."""
    if start < FIRST_REPORT or end > LAST_REPORT:
        raise UnsupportedDate(f"COT dates are known from {FIRST_REPORT} to {LAST_REPORT}")
    yield from (report for report in _reports() if start <= report <= end)


def _scheduled_release(report: date, closures: frozenset[date] = FEDERAL_CLOSURES) -> date:
    return add_business_days(report, 2 if report >= TWICE_WEEKLY_FROM else 3, federal_holidays, closures)


def release_date(report: date) -> date:
    """The day the report with positions as of `report` came out."""
    if isinstance(report, datetime):
        report = report.date()
    if not FIRST_REPORT <= report <= LAST_REPORT:
        raise UnsupportedDate(f"{report}: COT dates are known from {FIRST_REPORT} to {LAST_REPORT}")
    if report not in _reports():
        raise UnsupportedDate(f"{report} ({report:%A}) is not the known as-of date of a COT report")
    return IRREGULAR_RELEASES.get(report) or _scheduled_release(report)


def release_datetime(report: date) -> datetime:
    """The moment the report came out, in New York time."""
    return datetime.combine(release_date(report), RELEASE_TIME, tzinfo=NEW_YORK)


def latest_report(moment: datetime) -> date:
    """The as-of date of the newest report that was public at `moment` (which needs a time zone)."""
    if moment.tzinfo is None:
        raise ValueError("moment needs a time zone, for example ZoneInfo('America/New_York')")
    next_release = _scheduled_release(LAST_REPORT + timedelta(days=2))
    if moment >= datetime.combine(next_release, RELEASE_TIME, tzinfo=NEW_YORK):
        raise UnsupportedDate(f"a newer report than {LAST_REPORT} may be out by {moment}; its schedule is not known yet")
    known = bisect_right(_releases(), moment)
    if not known:
        raise UnsupportedDate(f"{moment}: no COT report known before {release_datetime(FIRST_REPORT)}")
    return _reports()[known - 1]
