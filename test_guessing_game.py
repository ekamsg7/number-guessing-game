"""Tests for the guessing game. Run them with: python -m unittest -v"""

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import guessing_game


def run_with_inputs(function, inputs):
    """Call function with fake typed inputs; return (its result, printed text)."""
    output = io.StringIO()
    # patch() temporarily replaces input(), so each call returns the next
    # item in the list instead of waiting for someone to type.
    with patch("builtins.input", side_effect=inputs), redirect_stdout(output):
        result = function()
    return result, output.getvalue()


class GetGuessTests(unittest.TestCase):
    def test_returns_a_number(self):
        guess, _ = run_with_inputs(guessing_game.get_guess, ["42"])
        self.assertEqual(guess, 42)

    def test_asks_again_after_invalid_input(self):
        guess, output = run_with_inputs(guessing_game.get_guess, ["abc", "", "7"])
        self.assertEqual(guess, 7)
        self.assertEqual(output.count("Please type a whole number."), 2)


class PlayTests(unittest.TestCase):
    def play_with_secret(self, secret, inputs):
        """Play a round where we choose the secret, so the result is predictable."""
        with patch("guessing_game.random.randint", return_value=secret):
            _, output = run_with_inputs(guessing_game.play, inputs)
        return output

    def test_correct_first_guess(self):
        output = self.play_with_secret(50, ["50"])
        self.assertIn("Correct! Number of guesses: 1", output)
        self.assertNotIn("too low", output)
        self.assertNotIn("too high", output)

    def test_low_guess_says_guess_higher(self):
        output = self.play_with_secret(50, ["49", "50"])
        self.assertIn("Your guess of 49 is too low. Guess higher.", output)
        self.assertNotIn("too high", output)

    def test_high_guess_says_guess_lower(self):
        output = self.play_with_secret(50, ["51", "50"])
        self.assertIn("Your guess of 51 is too high. Guess lower.", output)
        self.assertNotIn("too low", output)

    def test_invalid_input_does_not_count_as_a_guess(self):
        output = self.play_with_secret(50, ["10", "abc", "90", "50"])
        self.assertIn("Correct! Number of guesses: 3", output)

    def test_secret_is_picked_from_the_full_range(self):
        with patch("guessing_game.random.randint", return_value=50) as fake_randint:
            run_with_inputs(guessing_game.play, ["50"])
        fake_randint.assert_called_once_with(
            guessing_game.LOWEST, guessing_game.HIGHEST
        )


if __name__ == "__main__":
    unittest.main()
