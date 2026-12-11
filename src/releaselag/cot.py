"""CFTC Commitments of Traders: when each report became public.

A report holds positions as of a Tuesday and comes out at 15:30 New York time, three federal business days
later. That is normally the Friday. When the Tuesday itself is a federal holiday, CFTC uses Monday's positions and
still publishes on Friday.

Checked against CFTC's yearly release schedules for 2017 to 2026 and the dates of every report in that time.

CFTC said on 27 October 2026 that it will move to two reports a week by the end of 2026: Monday's positions on
Wednesday and Wednesday's on Friday. It gave no start date. Dates after the last scheduled 2026 report are
refused until the new schedule is out.
"""
from collections.abc import Iterator
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from . import UnsupportedDate
from .holidays import FEDERAL_CLOSURES, add_business_days, federal_holidays

NEW_YORK = ZoneInfo("America/New_York")
RELEASE_TIME = time(15, 30)
FIRST_REPORT = date(2016, 12, 27)
LAST_REPORT = date(2026, 12, 22)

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
}

# Weeks CFTC used Monday's positions although the Tuesday was a working day.
_MONDAY_REPORTS = frozenset({date(2020, 12, 21)})


def _report_of_week(tuesday: date) -> date:
    monday = tuesday - timedelta(days=1)
    return monday if tuesday in federal_holidays(tuesday.year) or monday in _MONDAY_REPORTS else tuesday


def report_dates(start: date, end: date) -> Iterator[date]:
    """The as-of dates of the reports between `start` and `end`, both included."""
    if start < FIRST_REPORT or end > LAST_REPORT:
        raise UnsupportedDate(f"COT dates are known from {FIRST_REPORT} to {LAST_REPORT}")
    tuesday = start + timedelta(days=(1 - start.weekday()) % 7)
    while (report := _report_of_week(tuesday)) <= end:
        if report >= start:
            yield report
        tuesday += timedelta(days=7)


def _scheduled_release(report: date, closures: frozenset[date] = FEDERAL_CLOSURES) -> date:
    return add_business_days(report, 3, federal_holidays, closures)


def release_date(report: date) -> date:
    """The day the report with positions as of `report` came out."""
    if isinstance(report, datetime):
        report = report.date()
    if not FIRST_REPORT <= report <= LAST_REPORT:
        raise UnsupportedDate(f"{report}: COT dates are known from {FIRST_REPORT} to {LAST_REPORT}")
    if report != _report_of_week(report + timedelta(days=(1 - report.weekday()) % 7)):
        raise UnsupportedDate(f"{report} ({report:%A}) is not the as-of date of a COT report")
    return IRREGULAR_RELEASES.get(report) or _scheduled_release(report)


def release_datetime(report: date) -> datetime:
    """The moment the report came out, in New York time."""
    return datetime.combine(release_date(report), RELEASE_TIME, tzinfo=NEW_YORK)


def latest_report(moment: datetime) -> date:
    """The as-of date of the newest report that was public at `moment` (which needs a time zone)."""
    if moment.tzinfo is None:
        raise ValueError("moment needs a time zone, for example ZoneInfo('America/New_York')")
    next_release = _scheduled_release(LAST_REPORT + timedelta(days=7))
    if moment >= datetime.combine(next_release, RELEASE_TIME, tzinfo=NEW_YORK):
        raise UnsupportedDate(f"a newer report than {LAST_REPORT} may be out by {moment}; its schedule is not known yet")
    report = min(moment.astimezone(NEW_YORK).date(), LAST_REPORT)
    tuesday = report - timedelta(days=(report.weekday() - 1) % 7) + timedelta(days=7)
    while (report := _report_of_week(tuesday)) >= FIRST_REPORT:
        if report <= LAST_REPORT and release_datetime(report) <= moment:
            return report
        tuesday -= timedelta(days=7)
    raise UnsupportedDate(f"{moment}: no COT report known before {release_datetime(FIRST_REPORT)}")
