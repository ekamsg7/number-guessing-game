"""A simple number guessing game. Run it with: python guessing_game.py"""

import random

# Constants go at the top so the game is easy to tweak.
LOWEST = 1
HIGHEST = 100


def get_guess():
    """Keep asking until the player types a whole number, then return it."""
    while True:
        text = input(f"Your guess ({LOWEST}-{HIGHEST}): ")
        try:
            # input() always returns a string, so convert it to an integer.
            return int(text)
        except ValueError:
            # int() raises ValueError for text like "abc", so we ask again.
            print("Please type a whole number.")


def play():
    """Play one round of the game."""
    # randint includes both ends, so 1 and 100 are both possible.
    secret = random.randint(LOWEST, HIGHEST)
    attempts = 0

    print(f"I'm thinking of a number between {LOWEST} and {HIGHEST}.")

    # Loop until the player guesses correctly; "break" ends the loop.
    while True:
        guess = get_guess()
        attempts += 1

        if guess < secret:
            print(f"Your guess of {guess} is too low. Guess higher.")
        elif guess > secret:
            print(f"Your guess of {guess} is too high. Guess lower.")
        else:
            print(f"Correct! Number of guesses: {attempts}")
            break


# True only when this file is run directly, not when it is imported.
if __name__ == "__main__":
    play()
