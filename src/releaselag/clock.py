"""Official New York release times of scheduled US releases, and fixing vendor calendars that drift from them."""
from datetime import datetime, time, timedelta
from zoneinfo import ZoneInfo

NEW_YORK = ZoneInfo("America/New_York")

RELEASE_TIMES: dict[str, time] = {
    "adp": time(8, 15),
    **dict.fromkeys(("cpi", "durable_goods", "employment_cost", "gdp", "housing_starts", "import_export_prices",
                     "jobless_claims", "nonfarm_payrolls", "pce", "ppi", "retail_sales", "trade_balance"), time(8, 30)),
    "industrial_production": time(9, 15),
    **dict.fromkeys(("consumer_confidence", "existing_home_sales", "ism_manufacturing", "ism_services", "jolts",
                     "new_home_sales", "pending_home_sales", "umich_sentiment"), time(10, 0)),
    "fomc": time(14, 0),
    "fomc_minutes": time(14, 0),
}


def release_time(name: str) -> time:
    """The official release time in New York."""
    try:
        return RELEASE_TIMES[name]
    except KeyError:
        raise ValueError(f"unknown release {name!r}; known: {', '.join(sorted(RELEASE_TIMES))}") from None


def snap(name: str, when: datetime, max_minutes: int = 90) -> datetime:
    """`when` in New York time, moved to the official time if it is at most `max_minutes` away from it.

    Vendor calendars are often 30 or 60 minutes out, mostly around clock changes. Anything further away is kept: it
    may be another release, such as the annual industrial production revision at noon.
    """
    if when.tzinfo is None:
        raise ValueError("when needs a time zone, for example timezone.utc")
    local = when.astimezone(NEW_YORK)
    official = datetime.combine(local.date(), release_time(name), tzinfo=NEW_YORK)
    return official if abs(official - local) <= timedelta(minutes=max_minutes) else local
