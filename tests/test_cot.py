import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import pytest

from releaselag import UnsupportedDate, cot

ET = ZoneInfo("America/New_York")
HERE = Path(__file__).parent
SCHEDULES = {int(y): {date.fromisoformat(d) for d in ds}
             for y, ds in json.loads((HERE / "cftc_schedules.json").read_text()).items()}
REPORT_DATES = [date.fromisoformat(d) for d in json.loads((HERE / "cftc_report_dates.json").read_text())]


def test_report_dates_match_every_report_cftc_has_published():
    assert list(cot.report_dates(REPORT_DATES[0], REPORT_DATES[-1])) == REPORT_DATES


# Announced after the schedule pages were saved: Juneteenth became a holiday on 17 June 2021.
MOVED_LATER = {date(2021, 6, 18): date(2021, 6, 21)}
# 21 December 2020 used Monday's positions because of a closure the planned schedule did not know about.
PLANNED_FROM_TUESDAY = {date(2020, 12, 21): date(2020, 12, 22)}
# Releases in weeks with a holiday on the Monday. CFTC lists them but does not say which day's positions they hold.
MONDAY_HOLIDAY_RELEASES = {date(2027, 1, 20), date(2027, 2, 17), date(2027, 6, 2), date(2027, 7, 7),
                           date(2027, 9, 8), date(2027, 10, 13)}
# The rule puts Wednesday 23 December 2026 on the 28th, which CFTC's page does not list.
NOT_LISTED = {date(2026, 12, 28)}


@pytest.mark.parametrize("year", sorted(SCHEDULES))
def test_rule_matches_cftc_schedule(year):
    """The pages show planned dates, so compare the plain rule without closures announced afterwards."""
    planned = {cot._scheduled_release(PLANNED_FROM_TUESDAY.get(r, r), closures=frozenset())
               for r in cot.report_dates(cot.FIRST_REPORT, cot.LAST_REPORT)}
    listed = {MOVED_LATER.get(d, d) for d in SCHEDULES[year]}
    assert {d for d in planned if d.year == year} - NOT_LISTED == listed - MONDAY_HOLIDAY_RELEASES
    assert {d for d in MONDAY_HOLIDAY_RELEASES if d.year == year} <= listed


@pytest.mark.parametrize("report, release", [
    (date(2026, 9, 22), date(2026, 9, 25)),    # ordinary week
    (date(2026, 9, 8), date(2026, 9, 11)),     # Monday holiday: no delay
    (date(2026, 3, 31), date(2026, 4, 3)),     # Good Friday is not a federal holiday
    (date(2026, 11, 10), date(2026, 11, 16)),  # Veterans Day on a Wednesday
    (date(2023, 7, 3), date(2023, 7, 7)),      # Tuesday holiday: Monday data, Friday release
    (date(2020, 12, 21), date(2020, 12, 28)),  # 24 December 2020 closure
    (date(2025, 1, 7), date(2025, 1, 13)),     # day of mourning
    (date(2025, 12, 23), date(2025, 12, 31)),  # 24 and 26 December 2025 closures
    (date(2025, 9, 30), date(2025, 11, 19)),   # 2025 shutdown
    (date(2025, 12, 16), date(2025, 12, 23)),
    (date(2023, 1, 31), date(2023, 2, 24)),    # ION incident
    (date(2023, 3, 14), date(2023, 3, 21)),
    (date(2018, 12, 24), date(2019, 2, 1)),    # 2018-19 shutdown
    (date(2019, 3, 5), date(2019, 3, 8)),
    (date(2026, 12, 8), date(2026, 12, 11)),   # the last weekly report
    (date(2026, 12, 14), date(2026, 12, 16)),  # twice a week from here: Monday on Wednesday
    (date(2026, 12, 16), date(2026, 12, 18)),  # and Wednesday on Friday
    (date(2026, 12, 23), date(2026, 12, 30)),  # not on CFTC's page: late on purpose
    (date(2026, 12, 30), date(2027, 1, 4)),    # New Year's Day
    (date(2027, 6, 16), date(2027, 6, 21)),    # Juneteenth, taken on the Friday
    (date(2027, 11, 24), date(2027, 11, 29)),  # Thanksgiving
])
def test_release_date(report, release):
    assert cot.release_date(report) == release


def test_releases_never_go_backwards():
    releases = [cot.release_date(r) for r in cot.report_dates(cot.FIRST_REPORT, cot.LAST_REPORT)]
    assert releases == sorted(releases)


@pytest.mark.parametrize("bad", [date(2026, 9, 23), date(2026, 9, 21), date(2026, 12, 15), date(2026, 12, 22),
                                 date(2027, 1, 18), date(2027, 12, 29), date(2010, 1, 5)])
def test_dates_without_a_known_report_are_refused(bad):
    with pytest.raises(UnsupportedDate):
        cot.release_date(bad)


def test_release_datetime_is_1530_new_york():
    assert cot.release_datetime(date(2026, 9, 22)) == datetime(2026, 9, 25, 15, 30, tzinfo=ET)


@pytest.mark.parametrize("moment, report", [
    (datetime(2026, 12, 11, 15, 29, tzinfo=ET), date(2026, 12, 1)),
    (datetime(2026, 12, 11, 15, 30, tzinfo=ET), date(2026, 12, 8)),
    (datetime(2026, 12, 11, 20, 30, tzinfo=timezone.utc), date(2026, 12, 8)),   # 15:30 in New York
    (datetime(2026, 11, 13, 18, 0, tzinfo=ET), date(2026, 11, 3)),
    (datetime(2025, 11, 12, 12, 0, tzinfo=ET), date(2025, 9, 23)),              # shutdown: seven weeks old
    (datetime(2026, 12, 16, 15, 29, tzinfo=ET), date(2026, 12, 8)),
    (datetime(2026, 12, 16, 15, 30, tzinfo=ET), date(2026, 12, 14)),
    (datetime(2026, 12, 25, 12, 0, tzinfo=ET), date(2026, 12, 21)),
    (datetime(2026, 12, 29, 12, 0, tzinfo=ET), date(2026, 12, 21)),             # not sure the next one is out
    (datetime(2027, 1, 21, 12, 0, tzinfo=ET), date(2027, 1, 13)),               # holiday Monday: late on purpose
])
def test_latest_report(moment, report):
    assert cot.latest_report(moment) == report


def test_latest_report_agrees_with_release_datetime():
    for report in cot.report_dates(date(2017, 1, 3), cot.LAST_REPORT):
        at = cot.release_datetime(report)
        assert cot.latest_report(at) >= report
        assert cot.latest_report(at - timedelta(seconds=1)) < report


def test_latest_report_needs_a_time_zone():
    with pytest.raises(ValueError, match="time zone"):
        cot.latest_report(datetime(2026, 12, 11, 15, 0))


@pytest.mark.parametrize("moment", [datetime(2015, 1, 1, tzinfo=ET), datetime(2028, 1, 4, tzinfo=ET)])
def test_latest_report_outside_the_verified_range(moment):
    with pytest.raises(UnsupportedDate):
        cot.latest_report(moment)
