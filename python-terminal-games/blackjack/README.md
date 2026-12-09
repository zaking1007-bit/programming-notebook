# Blackjack

## Overview and rules

Build a one-player, casino-style Blackjack game against a dealer. A standard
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

## Classes and methods to implement

### `deck.py`

- `Suit` and `Rank`: finite names for card suits and ranks.
- `Card.blackjack_value`: return the card's base Blackjack value; treat Ace as
  11 here so `Hand` can adjust it.
- `Deck.standard()`: create each rank/suit combination exactly once.
- `Deck.shuffle(rng)`: shuffle in place using the injected random generator.
- `Deck.draw()`: remove and return a card; raise `IndexError` when empty.
- `Deck.remaining`: report how many cards can still be drawn.

### `hand.py`

- `Hand.add_card(card)`: append one card.
- `Hand.value`: total cards, lowering Aces from 11 to 1 as needed.
- `Hand.is_blackjack`: true only for a two-card hand totaling 21.
- `Hand.is_bust`: true when the best hand value is over 21.

### `player.py`

- `Player`: store a name, current hand, wins, and losses.
- `Player.record_result(outcome)`: update the record for a win or loss;
  pushes do not change it.

### `game.py`

- `PlayerAction` and `RoundOutcome`: names for accepted actions and results.
- `Game.start_round()`: reset hands and deal the opening cards.
- `Game.player_action(action)`: apply hit/stand and reject unknown actions or
  actions made after the player's turn has ended.
- `Game.play_dealer_turn()`: draw until the dealer reaches at least 17.
- `Game.determine_outcome()`: return the round result, including busts,
  Blackjack, and pushes.
- `Game.settle_round()`: update the player's record once for a completed
  round.

### `main.py`

- `run_cli(input_fn, output_fn)`: coordinate prompts and display while calling
  the game API. Keep rules and state transitions out of this module.

## Milestones

1. **Cards and deck** — implement `Card.blackjack_value`,
   `Deck.standard`, `shuffle`, `draw`, and `remaining`. Learn enums,
   combinations, lists, and injected randomness. Pass `tests/test_deck.py`.
2. **Hand calculations** — implement the `Hand` methods. Work through multiple
   Aces and bust boundaries. Learn aggregation and edge-case reasoning. Pass
   `tests/test_hand.py`.
3. **Player and dealer** — implement `Player.record_result` and dealer policy.
   Learn composition and simple state tracking. Pass `tests/test_player.py`
   and dealer-related tests in `tests/test_game.py`.
4. **Round flow** — implement the remaining `Game` methods. Learn enums,
   validation, state machines, and outcome comparisons. Pass all game tests.
5. **Terminal interface** — implement `run_cli` using injectable input/output
   callables. Learn separation of concerns and testable I/O. Try complete
   rounds manually.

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
- Add betting and a bankroll after the basic game works.
- Add a replay prompt without putting input logic into `Game`.
