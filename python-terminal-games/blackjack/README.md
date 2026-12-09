# Blackjack

## Overview and rules

A one-player, casino-style Blackjack game against a dealer. A standard
deck contains 52 unique cards. Number cards are worth their number; J, Q, and K
are worth 10; an Ace is worth 1 or 11, whichever produces the best non-busting
hand (or the lower value when every choice busts).

The player can hit or stand. A hand over 21 busts. A two-card 21 is Blackjack.
After the player stands, the dealer draws while below 17 and then stands.
Compare non-busted totals: the higher total wins, equal totals push. A
Blackjack beats a non-Blackjack 21. Track wins and losses over multiple rounds;
a push changes neither. This starter focuses on a single player and does not
include betting or splitting.

## Architecture

- `deck.py`: suits, ranks, cards, and a shuffled/drawable deck.
- `hand.py`: cards in one hand and hand calculations.
- `player.py`: player identity and round record.
- `game.py`: round sequencing, dealer policy, and outcome decisions.
- `main.py`: terminal prompts and display only.
- `tests/`: behavior contracts grouped by component.

## How to play

Run the game from the `python-terminal-games/` directory:

```text
python -m blackjack.main
```

You can also run `python3 main.py` from the `blackjack/` directory.

Enter `hit` to draw a card or `stand` to keep your hand. The dealer draws below
17, then the final hands and running win/loss record are displayed. Enter `y`
to play another round or `n` to quit.

Cards are shown in compact boxes, with suit colors in interactive terminals.
Set `NO_COLOR` to disable color.

## Code organization

- `deck.py`: suits, ranks, cards, and a shuffled/drawable deck.
- `hand.py`: cards in one hand and hand calculations.
- `player.py`: player identity and round record.
- `game.py`: round sequencing, dealer policy, and outcome decisions.
- `main.py`: terminal prompts and display only.
- `tests/`: behavior contracts grouped by component.

## Python concepts

Enums, dataclasses, type annotations, lists, object composition, exceptions,
random-number injection, branching, and small state machines.

## Run and test

From `python-terminal-games/`, run the completed game with
`python -m blackjack.main`. Run its suite with
`python -m pytest blackjack/tests`.

## Optional challenges

- Reshuffle when the deck is exhausted.
- Add a configurable number of decks.
- Add betting and a bankroll.
