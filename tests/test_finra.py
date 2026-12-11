import json
from datetime import date, timedelta
from pathlib import Path

import pytest

from releaselag import UnsupportedDate, finra

OFFICIAL = {date.fromisoformat(a): date.fromisoformat(b) for a, b in
            json.loads((Path(__file__).parent / "finra_short_interest.json").read_text()).items()}
# FINRA's table was printed before the 9 January 2025 closure was announced; the rule counts the closure.
MOVED = {date(2024, 12, 31): date(2025, 1, 13)}


@pytest.mark.parametrize("settlement", sorted(OFFICIAL))
def test_short_interest_matches_finra_schedule(settlement):
    assert finra.short_interest_publication_date(settlement) == MOVED.get(settlement, OFFICIAL[settlement])


def test_settlement_dates_match_finra_schedule():
    for year in (2021, 2023, 2025, 2027):
        assert finra.short_interest_settlement_dates(year) == [d for d in sorted(OFFICIAL) if d.year == year]


def test_short_interest_counts_from_the_day_after_publication():
    assert finra.latest_short_interest(date(2027, 1, 12)) == date(2026, 12, 15)   # published that day, hour not stated
    assert finra.latest_short_interest(date(2027, 1, 13)) == date(2026, 12, 31)


def test_a_fixed_eleven_day_lag_would_look_ahead():
    settlement = date(2026, 12, 31)
    assert finra.short_interest_publication_date(settlement) - settlement == timedelta(days=12)


@pytest.mark.parametrize("bad", [date(2026, 12, 30), date(2018, 1, 12), date(2028, 1, 14)])
def test_not_a_settlement_date(bad):
    with pytest.raises(UnsupportedDate):
        finra.short_interest_publication_date(bad)


@pytest.mark.parametrize("bad", [date(2020, 1, 2), date(2028, 2, 1)])
def test_latest_short_interest_outside_range(bad):
    with pytest.raises(UnsupportedDate):
        finra.latest_short_interest(bad)


def test_margin_debt():
    assert finra.margin_release_date(2026, 7) == date(2026, 8, 25)
    assert finra.margin_release_date(2025, 12) == date(2026, 1, 25)
    assert finra.latest_margin_month(date(2026, 8, 24)) == (2026, 6)
    assert finra.latest_margin_month(date(2026, 8, 25)) == (2026, 7)
    assert finra.latest_margin_month(date(2026, 1, 10)) == (2025, 11)
    with pytest.raises(ValueError):
        finra.margin_release_date(2026, 13)
