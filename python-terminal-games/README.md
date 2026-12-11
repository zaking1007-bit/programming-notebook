# Python Terminal Games

Independent Python games and learning projects: Blackjack, a civilization
simulator, Snake, and a fully playable terminal Klondike Solitaire game.

## Project map

- `blackjack/` teaches object composition, collections, enums, and game flow.
- `civilization/` builds on those ideas with state changes over turns,
  resource accounting, and injected random events.
- `snake/` practices coordinate-based state, movement, collision rules, and
  separating game logic from input and display.
- `solitaire/` is a complete Rich-powered Klondike game with draw-one/draw-three,
  undo, persistent scores, and keyboard-friendly commands.

Each directory is an importable package with its own instructions and pytest
suite. The packages are independent; the first three are learning projects,
while Solitaire is ready to play.

## Setup

From this directory, create and activate a virtual environment if desired:

```text
python -m venv .venv
```

Install the project's dependencies:

```text
python -m pip install -r requirements.txt
```

Launch a game:

```text
python -m blackjack.main
python -m civilization.main
python -m snake.main
python -m solitaire.main
```

Run all tests from this directory:

```text
python -m pytest
```

Some starter-project tests are specifications and may fail with
`NotImplementedError` until those projects are implemented. Import and
collection errors, by contrast, indicate a setup issue.

## How to learn with this repository

1. Read the game's README and inspect the associated tests.
2. Implement one milestone at a time, starting with the smallest data model.
3. Run only the tests for that milestone, then run the complete test suite.
4. Keep terminal input and output in `main.py`; keep rules in the other modules.
5. Add a focused test before taking on an optional challenge.

The Blackjack, Civilization, and Snake directories remain starter projects;
their test names and docstrings describe the intended behavior.
