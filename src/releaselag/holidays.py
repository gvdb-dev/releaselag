"""US federal and stock exchange holidays, worked out from the rules.

The two calendars differ: the exchanges trade on Columbus Day and Veterans Day and close on Good Friday.
CFTC reports follow the federal one, FINRA short interest the exchange one.
"""
from collections.abc import Callable
from datetime import date, timedelta
from functools import lru_cache

# One-off closures of federal offices, on top of the holidays. Each can push back a CFTC report.
FEDERAL_CLOSURES = frozenset({
    date(2018, 12, 5),     # day of mourning, President George H. W. Bush
    date(2020, 12, 24),
    date(2025, 1, 9),      # day of mourning, President Carter
    date(2025, 12, 24),
    date(2025, 12, 26),
})

# One-off full-day closures of the stock exchanges.
EXCHANGE_CLOSURES = frozenset({date(2018, 12, 5), date(2025, 1, 9)})

_DAY = timedelta(days=1)


def _nth(year: int, month: int, weekday: int, n: int) -> date:
    """The n-th weekday (Monday = 0) of a month; n = -1 is the last one."""
    if n > 0:
        first = date(year, month, 1)
        return first + timedelta(days=(weekday - first.weekday()) % 7 + 7 * (n - 1))
    last = date(year + month // 12, month % 12 + 1, 1) - _DAY
    return last - timedelta(days=(last.weekday() - weekday) % 7)


def _observed(day: date) -> date:
    """Saturday holidays are taken on Friday, Sunday ones on Monday."""
    return {5: day - _DAY, 6: day + _DAY}.get(day.weekday(), day)


def _good_friday(year: int) -> date:
    a, b, c = year % 19, year // 100, year % 100
    h = (19 * a + b - b // 4 - (b - (b + 8) // 25 + 1) // 3 + 15) % 30
    k = (32 + 2 * (b % 4) + 2 * (c // 4) - h - c % 4) % 7
    m = (a + 11 * h + 22 * k) // 451
    month, day = divmod(h + k - 7 * m + 114, 31)
    return date(year, month, day + 1) - 2 * _DAY


@lru_cache(maxsize=None)
def federal_holidays(year: int) -> frozenset[date]:
    """Federal holidays falling in `year`, on the day they are observed."""
    days = {_observed(date(y, 1, 1)) for y in (year, year + 1)} | {
        _nth(year, 1, 0, 3), _nth(year, 2, 0, 3), _nth(year, 5, 0, -1), _observed(date(year, 7, 4)),
        _nth(year, 9, 0, 1), _nth(year, 10, 0, 2), _observed(date(year, 11, 11)), _nth(year, 11, 3, 4),
        _observed(date(year, 12, 25))}
    if year >= 2021:
        days.add(_observed(date(year, 6, 19)))
    return frozenset(d for d in days if d.year == year)


@lru_cache(maxsize=None)
def exchange_holidays(year: int) -> frozenset[date]:
    """Full-day stock exchange holidays in `year`, without one-off closures."""
    days = {_nth(year, 1, 0, 3), _nth(year, 2, 0, 3), _good_friday(year), _nth(year, 5, 0, -1),
            _observed(date(year, 7, 4)), _nth(year, 9, 0, 1), _nth(year, 11, 3, 4), _observed(date(year, 12, 25))}
    new_year = date(year, 1, 1)
    if new_year.weekday() != 5:          # a Saturday New Year's Day is not made up on the Friday
        days.add(_observed(new_year))
    if year >= 2022:
        days.add(_observed(date(year, 6, 19)))
    return frozenset(days)


def add_business_days(day: date, n: int, holidays: Callable[[int], frozenset[date]],
                      closures: frozenset[date] = frozenset()) -> date:
    """The n-th weekday after `day` that is neither a holiday nor a closure."""
    while n:
        day += _DAY
        if day.weekday() < 5 and day not in holidays(day.year) and day not in closures:
            n -= 1
    return day
