"""Random event definitions and an injectable event selector."""

from dataclasses import dataclass, field
from random import Random
from typing import TYPE_CHECKING

from civilization.resources import Resources

if TYPE_CHECKING:
    from civilization.civilization import Civilization


@dataclass(frozen=True)
class Event:
    """A named change to a civilization's resources and population."""

    name: str
    resource_change: Resources = field(default_factory=Resources)
    population_change: int = 0

    def apply(self, civilization: "Civilization") -> None:
        """Apply this event's resource and population changes."""
        # TODO: Apply positive and negative changes without invalid state.
        raise NotImplementedError


@dataclass
class EventGenerator:
    """Choose from supplied events using a caller-controlled random generator."""

    events: list[Event]
    rng: Random

    def next_event(self) -> Event | None:
        """Return a randomly selected event, or None when no events exist."""
        # TODO: Use rng rather than module-global randomness.
        raise NotImplementedError


def starter_events() -> list[Event]:
    """Return fresh, mild positive and negative events for the initial game."""
    # TODO: Add events that change resources and/or population by small amounts.
    raise NotImplementedError
