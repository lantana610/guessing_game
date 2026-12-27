import random


def generate_secret_number(low=1, high=100):
    """Return a random integer between low and high, inclusive."""
    if low >= high:
        raise ValueError("low must be less than high.")
    return random.randint(low, high)

def evaluate_guess(secret, guess):
    """Compare guess to secret.

    Returns:
        "correct" if guess == secret
        "too high" if guess > secret
        "too low" if guess < secret
    """

    if guess == secret:
        return "correct"
    if guess > secret:
        return "too high"
    return "too low"
