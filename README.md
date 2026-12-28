# guessing_game

# Task 4: Number Guessing Game

## Objective
A game where the computer picks a random number from 1 to 100 and
the player guesses until they get it right, with hints and a guess counter.
## How to run
    cd task4_guessing_game
    python3 main.py

## Features
- Random number between 1 and 100
- "Too high" / "Too low" hints
- Tracks number of guesses
- Input validation (non-numbers, out-of-range rejected without counting)
- Play again loop
- Every session logged to sample_output.txt

## Sample run
    Your guess: 50
    Too low! Try again.
    Your guess: 75
    Too high! Try again.
    Your guess: 62
    Correct! The number was 62.
    You got it in 3 guess(es).

## Test cases
- Guess equals secret → "correct"
- Guess > secret → "too high"
- Guess < secret → "too low"
- Non-numeric input → error message, no guess counted
- Out-of-range input → error message, no guess counted