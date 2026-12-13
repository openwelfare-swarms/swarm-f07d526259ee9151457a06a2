"""Rectangle area."""


def rectangle_area(width, height):
    """Return the area of a rectangle with the given width and height.

    >>> rectangle_area(3, 4)
    12
    >>> rectangle_area(2.5, 2)
    5.0
    >>> rectangle_area(0, 7)
    0
    >>> rectangle_area(-1, 2)
    Traceback (most recent call last):
    ...
    ValueError: width and height must be non-negative
    """
    if width < 0 or height < 0:
        raise ValueError("width and height must be non-negative")
    return width * height
