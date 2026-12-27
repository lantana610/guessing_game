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
            
