import datetime
from collections.abc import Sequence
from collections.abc import Set as AbstractSet


def greater_than(value):
    """``'>value'``."""
    return ">" + _stringify_predicate_value(value)


def less_than(value):
    """``'<value'``."""
    return "<" + _stringify_predicate_value(value)


def not_equal(value):
    """``'<>value'``."""
    return "<>" + _stringify_predicate_value(value)


def inclusive_range(left, right):
    """``'left--right'``."""
    return _stringify_predicate_value(left) + "--" + _stringify_predicate_value(right)


def like(value):
    """``'~~value'``."""
    return "~~" + _stringify_predicate_value(value)


def startswith(value):
    """``'^value'``."""
    return "^" + _stringify_predicate_value(value)


def _stringify_predicate_value(value):
    """Convert Python objects to Space-Track compatible strings

    - Booleans (``True`` -> ``'true'``)
    - Sequences and sets (``[25544, 34602]`` -> ``'25544,34602'``)
    - dates/datetimes (``date(2015, 12, 23)`` -> ``'2015-12-23'``)
    - ``None`` -> ``'null-val'``
    """
    if isinstance(value, bool):
        return str(value).lower()
    elif isinstance(value, (bytes, bytearray, memoryview)):
        raise TypeError(
            f"predicate values of type {type(value).__name__!r} are not supported"
        )
    elif isinstance(value, (Sequence, AbstractSet)) and not isinstance(value, str):
        return ",".join(_stringify_predicate_value(x) for x in value)
    elif isinstance(value, datetime.datetime):
        if value.tzinfo is not None:
            value = value.astimezone(datetime.UTC).replace(tzinfo=None)
        return value.isoformat(sep=" ")
    elif isinstance(value, datetime.date):
        return value.isoformat()
    elif value is None:
        return "null-val"
    else:
        return str(value)
