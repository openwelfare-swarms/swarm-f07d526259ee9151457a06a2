"""Circle area."""

import math


def circle_area(radius: float) -> float:
    """Return the area of a circle with the given radius.

    >>> circle_area(0)
    0.0
    >>> round(circle_area(2), 4)
    12.5664
    >>> circle_area(-1)
    Traceback (most recent call last):
    ...
    ValueError: radius must be non-negative
    """
    if radius < 0:
        raise ValueError("radius must be non-negative")
    return math.pi * radius * radius
