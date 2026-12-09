"""Behavior specifications for civilization events."""

import random

from civilization.civilization import Civilization
from civilization.events import Event, EventGenerator, starter_events
from civilization.population import Population
from civilization.resources import Resources


def test_event_applies_resource_and_population_changes() -> None:
    """An event changes only the balances and population described by it."""
    civilization = Civilization(
        Resources(food=5, wood=2), Population(count=3, base_housing=4)
    )
    Event("Good harvest", Resources(food=2, wood=-1), population_change=1).apply(
        civilization
    )
    assert civilization.resources == Resources(food=7, wood=1)
    assert civilization.population.count == 4


def test_event_cannot_create_negative_resource_or_population_state() -> None:
    """Negative event effects are bounded at zero for simple, valid game state."""
    civilization = Civilization(
        Resources(food=1), Population(count=1, base_housing=1)
    )
    Event("Hard winter", Resources(food=-5), population_change=-3).apply(
        civilization
    )
    assert civilization.resources.food == 0
    assert civilization.population.count == 0


def test_event_generator_is_repeatable_with_a_seed() -> None:
    """Equal seeded generators select the same sequence from the same events."""
    events = starter_events()
    first = EventGenerator(events, random.Random(23))
    second = EventGenerator(events, random.Random(23))
    assert [first.next_event() for _ in range(5)] == [
        second.next_event() for _ in range(5)
    ]


def test_empty_event_generator_returns_no_event() -> None:
    """An empty event collection is a valid no-event configuration."""
    assert EventGenerator([], random.Random(0)).next_event() is None


def test_starter_events_are_fresh_lists() -> None:
    """Editing a returned event catalog does not change future catalogs."""
    first = starter_events()
    first.clear()
    assert starter_events()
