import random


def generate_secret_number(low=1, high=100):
    """Return a random integer between low and high, inclusive."""
    if low >= high:
        raise ValueError("low must be less than high.")
    return random.randint(low, high)