# Python Terminal Games

Three small, independent Python projects for learning by implementation:
Blackjack, a civilization simulator, and Snake. The starter code provides
interfaces and TODOs; it intentionally does not implement game behavior.

## Project map

- `blackjack/` teaches object composition, collections, enums, and game flow.
- `civilization/` builds on those ideas with state changes over turns,
  resource accounting, and injected random events.
- `snake/` practices coordinate-based state, movement, collision rules, and
  separating game logic from input and display.

Each directory is an importable package and has its own instructions, starter
modules, and pytest suite. The packages are independent; implement them in any
order. A suggested progression is Blackjack, Civilization, then Snake.

## Setup

From this directory, create and activate a virtual environment if desired:

```text
python -m venv .venv
```

Install the single development dependency:

```text
python -m pip install -r requirements.txt
```

Run an individual game after implementing its terminal interface:

```text
python -m blackjack.main
python -m civilization.main
python -m snake.main
```

Run all tests from this directory:

```text
python -m pytest
```

The starter tests are specifications, so they are expected to fail with
`NotImplementedError` until you implement the corresponding TODOs. Import and
collection errors, by contrast, indicate a setup issue.

## How to learn with this repository

1. Read the game's README and inspect the associated tests.
2. Implement one milestone at a time, starting with the smallest data model.
3. Run only the tests for that milestone, then run the complete game suite.
4. Keep terminal input and output in `main.py`; keep rules in the other modules.
5. Add a focused test before taking on an optional challenge.

Do not try to make every test pass at once. The test names and docstrings are
intended to make the expected behavior discoverable while leaving the code to
you.
