# Number Guessing Game

A simple command-line game written in Python as a learning exercise. The computer picks a number from 1 to 100, and you guess until you find it. After each guess, it tells you whether you were too low or too high.

## Play

You need Python 3. There is nothing else to install.

```
python guessing_game.py
```

Example round:

```
I'm thinking of a number between 1 and 100.
Your guess (1-100): 50
Your guess of 50 is too low. Guess higher.
Your guess (1-100): 75
Your guess of 75 is too high. Guess lower.
Your guess (1-100): 63
Correct! Number of guesses: 3
```

To change the range, edit `LOWEST` and `HIGHEST` at the top of `guessing_game.py`.

## Run the tests

```
python -m unittest -v
```

## Files

- `guessing_game.py`: the game
- `test_guessing_game.py`: the tests
