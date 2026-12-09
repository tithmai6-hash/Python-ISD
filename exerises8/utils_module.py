def add(a, b):
    """Return the sum of two values."""
    return a + b

def average(values):
    """Return the arithmetic mean of a non-empty iterable."""
    values = list(values)
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)

def is_even(number):
    """Return whether an integer is even."""
    return number % 2 == 0
