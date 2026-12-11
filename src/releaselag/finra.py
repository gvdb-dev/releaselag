"""FINRA short interest and margin debt: when the figures became public.

Short interest is published seven exchange business days after the settlement date. Checked against 128 settlement
dates in FINRA's schedules for 2020, 2021, 2023, 2025 and 2027 and parts of 2024 and 2026.

Margin debt has no fixed date. FINRA says it "generally" updates the page in the third week of the next month, so
the date here is an estimate that is late on purpose.
"""
from datetime import date, datetime, timedelta

from . import UnsupportedDate
from .holidays import EXCHANGE_CLOSURES, add_business_days, exchange_holidays

FIRST_YEAR, LAST_YEAR = 2020, 2027
MARGIN_RELEASE_DAY = 25


def _on_or_before(day: date) -> date:
    while day.weekday() > 4 or day in exchange_holidays(day.year) or day in EXCHANGE_CLOSURES:
        day -= timedelta(days=1)
    return day


def short_interest_settlement_dates(year: int) -> list[date]:
    """The two settlement dates of each month: the 15th and the last day, or the business day before."""
    if not FIRST_YEAR <= year <= LAST_YEAR:
        raise UnsupportedDate(f"{year}: short interest dates are known for {FIRST_YEAR} to {LAST_YEAR}")
    ends = [date(year + m // 12, m % 12 + 1, 1) - timedelta(days=1) for m in range(1, 13)]
    return sorted(_on_or_before(d) for end in ends for d in (end.replace(day=15), end))


def short_interest_publication_date(settlement: date) -> date:
    """The day FINRA published short interest for `settlement`. FINRA does not state the hour."""
    if isinstance(settlement, datetime):
        settlement = settlement.date()
    if settlement not in short_interest_settlement_dates(settlement.year):
        raise UnsupportedDate(f"{settlement} is not a short interest settlement date")
    return add_business_days(settlement, 7, exchange_holidays, EXCHANGE_CLOSURES)


def latest_short_interest(day: date) -> date:
    """The newest settlement date that was public before `day` began."""
    if isinstance(day, datetime):
        day = day.date()
    known = [s for y in range(max(FIRST_YEAR, day.year - 1), min(LAST_YEAR, day.year) + 1)
             for s in short_interest_settlement_dates(y) if short_interest_publication_date(s) < day]
    if not known or day > date(LAST_YEAR + 1, 1, 25):
        raise UnsupportedDate(f"{day}: short interest dates are known for {FIRST_YEAR} to {LAST_YEAR}")
    return known[-1]


def margin_release_date(year: int, month: int) -> date:
    """Estimated: the 25th of the month after. FINRA is normally earlier."""
    if not 1 <= month <= 12:
        raise ValueError(f"month must be 1 to 12, not {month}")
    return date(year + month // 12, month % 12 + 1, MARGIN_RELEASE_DAY)


def latest_margin_month(day: date) -> tuple[int, int]:
    """(year, month) of the newest margin debt figures that were safely public on `day`."""
    back = 1 if day.day >= MARGIN_RELEASE_DAY else 2
    months = day.year * 12 + day.month - 1 - back
    return months // 12, months % 12 + 1
