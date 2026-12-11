"""When was this US macro number actually public?"""


class UnsupportedDate(ValueError):
    """The date is outside what has been checked against the publisher, or is not a report date at all."""


from . import clock, cot, finra, holidays  # noqa: E402

__all__ = ["UnsupportedDate", "clock", "cot", "finra", "holidays"]
__version__ = "0.1.0"
