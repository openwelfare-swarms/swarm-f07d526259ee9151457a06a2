"""Triangle area."""


def triangle_area(base, height):
    """Return the area of a triangle from its base and height.

    >>> triangle_area(3, 4)
    6.0
    >>> triangle_area(0, 5)
    0.0
    >>> triangle_area(-1, 2)
    Traceback (most recent call last):
    ...
    ValueError: base and height must be non-negative
    """
    if base < 0 or height < 0:
        raise ValueError("base and height must be non-negative")
    return 0.5 * base * height
