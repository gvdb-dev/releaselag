from datetime import date

from releaselag.holidays import add_business_days, exchange_holidays, federal_holidays


def test_federal_holidays_2026():
    assert sorted(federal_holidays(2026)) == [
        date(2026, 1, 1), date(2026, 1, 19), date(2026, 2, 16), date(2026, 5, 25), date(2026, 6, 19), date(2026, 7, 3),
        date(2026, 9, 7), date(2026, 10, 12), date(2026, 11, 11), date(2026, 11, 26), date(2026, 12, 25)]


def test_new_year_on_a_saturday_belongs_to_the_year_before():
    assert date(2021, 12, 31) in federal_holidays(2021)
    assert date(2021, 12, 31) not in exchange_holidays(2021)     # the exchanges stay open


def test_exchange_holidays_2026():
    assert sorted(exchange_holidays(2026)) == [
        date(2026, 1, 1), date(2026, 1, 19), date(2026, 2, 16), date(2026, 4, 3), date(2026, 5, 25), date(2026, 6, 19),
        date(2026, 7, 3), date(2026, 9, 7), date(2026, 11, 26), date(2026, 12, 25)]


def test_add_business_days_over_a_year_end():
    assert add_business_days(date(2025, 12, 30), 3, federal_holidays) == date(2026, 1, 5)
