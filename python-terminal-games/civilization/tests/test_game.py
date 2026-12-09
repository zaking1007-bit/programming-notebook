"""Behavior specifications for turn sequencing and survival."""

import random

from civilization.buildings import Building
from civilization.civilization import Civilization
from civilization.events import Event, EventGenerator
from civilization.game import Game
from civilization.population import Population
from civilization.resources import Resources


def make_game(
    civilization: Civilization, event: Event | None = None
) -> Game:
    """Construct a game whose random-event result is deterministic."""
    events = [] if event is None else [event]
    return Game(civilization, EventGenerator(events, random.Random(0)))


def test_turn_collects_then_consumes_then_grows_then_applies_event() -> None:
    """A complete turn follows the specified order and increments turn count."""
    farm = Building("Farm", Resources(), Resources(food=5))
    civilization = Civilization(
        Resources(food=0),
        Population(count=2, base_housing=4),
        [farm],
    )
    game = make_game(civilization, Event("Gift", Resources(gold=1)))
    assert game.advance_turn()
    assert game.turn == 1
    assert civilization.resources == Resources(food=1, gold=1)
    assert civilization.population.count == 3


def test_turn_shortage_can_end_the_game() -> None:
    """The game reports game over when starvation removes the final resident."""
    civilization = Civilization(
        Resources(food=0), Population(count=1, base_housing=2)
    )
    game = make_game(civilization)
    assert not game.advance_turn()
    assert game.turn == 1
    assert not civilization.is_alive


def test_surviving_turn_returns_true_and_no_event_is_valid() -> None:
    """A surviving civilization can advance even when the event list is empty."""
    civilization = Civilization(
        Resources(food=10), Population(count=2, base_housing=3)
    )
    assert make_game(civilization).advance_turn()
    assert civilization.is_alive
