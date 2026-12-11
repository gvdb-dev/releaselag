from datetime import datetime, time, timezone
from zoneinfo import ZoneInfo

import pytest

from releaselag import clock

ET = ZoneInfo("America/New_York")
UTC = timezone.utc


def test_release_time():
    assert clock.release_time("cpi") == time(8, 30)
    assert clock.release_time("industrial_production") == time(9, 15)
    assert clock.release_time("fomc") == time(14, 0)


def test_unknown_release_lists_the_known_ones():
    with pytest.raises(ValueError, match="cpi"):
        clock.release_time("cpi_yoy")


@pytest.mark.parametrize("name, vendor, expected", [
    ("ism_manufacturing", datetime(2026, 11, 2, 14, 0, tzinfo=UTC), datetime(2026, 11, 2, 10, 0, tzinfo=ET)),
    ("retail_sales", datetime(2026, 10, 15, 13, 30, tzinfo=UTC), datetime(2026, 10, 15, 8, 30, tzinfo=ET)),
    ("housing_starts", datetime(2026, 10, 27, 12, 0, tzinfo=UTC), datetime(2026, 10, 27, 8, 30, tzinfo=ET)),
    ("cpi", datetime(2026, 12, 10, 13, 30, tzinfo=UTC), datetime(2026, 12, 10, 8, 30, tzinfo=ET)),
])
def test_snap_corrects_small_slips(name, vendor, expected):
    out = clock.snap(name, vendor)
    assert out == expected and out.utcoffset() == expected.utcoffset()


def test_snap_leaves_a_different_release_alone():
    noon = datetime(2026, 11, 24, 12, 0, tzinfo=ET)      # annual revision of industrial production
    assert clock.snap("industrial_production", noon) == noon


def test_snap_needs_a_time_zone():
    with pytest.raises(ValueError, match="time zone"):
        clock.snap("cpi", datetime(2026, 12, 10, 8, 30))
