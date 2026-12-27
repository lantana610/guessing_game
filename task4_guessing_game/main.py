import sys
from datetime import datetime
from task4_guessing_game import generate_secret_number, evaluate_guess


class Tee:
    """Write to both the terminal and the log file."""
    def __init__(self, *streams):
        self.streams = streams

    def write(self, data):
        for s in self.streams:
            s.write(data)

    def flush(self):
        for s in self.streams:
            s.flush()

def main():
    log_file = open("sample_output.txt", "a")
    original_stdout = sys.stdout
    sys.stdout = Tee(sys.stdout, log_file)

    try:
        print(f"\n=== Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ===")
        print("=" * 40)
        print("Number Guessing Game")
        print("=" * 40)

        while True:
            secret = generate_secret_number(1, 100)
            guess_count = 0

            print("\nI'm thinking of a number between 1 and 100.")
            print("Try to guess it!")

            # --- inner loop: keep guessing until correct ---
            while True:
                try:
                    guess = int(input("Your guess: "))
                except ValueError:
                    print("Please enter a whole number.")
                    continue
                if guess < 1 or guess > 100:
                    print("Out of range — pick a number between 1 and 100.")
                    continue

                guess_count += 1
                result = evaluate_guess(secret, guess)

                if result == "correct":
                    print(f"\nCorrect! The number was {secret}.")
                    print(f"You got it in {guess_count} guess(es).")
                    break
                elif result == "too high":
                    print("Too high! Try again.")
                else:
                    print("Too low! Try again.")
                
                # --- play again or exit ---
            choice = input(
                "\nPress Enter to play again, or type 'exit' to quit: "
            ).strip().lower()

            if choice in ("exit", "quit", "q", "no", "n"):
                print("Thanks for playing. Goodbye!")
                break
    except KeyboardInterrupt:
        print("\n\nInterrupted. Goodbye!")

    finally:
        sys.stdout = original_stdout
        log_file.close()


if __name__ == "__main__":
    main()        