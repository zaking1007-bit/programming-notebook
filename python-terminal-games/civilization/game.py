"""Turn sequencing for the civilization simulator."""

from dataclasses import dataclass

from civilization.civilization import Civilization
from civilization.events import EventGenerator


@dataclass
class Game:
    """A civilization's turn counter and event source."""

    civilization: Civilization
    event_generator: EventGenerator
    turn: int = 0

    def advance_turn(self) -> bool:
        """Run one complete turn and return whether the civilization survives."""
        # TODO: Collect, consume, grow, apply an event, check survival, then
        # increment the turn. Preserve this order for predictable outcomes.
        raise NotImplementedError
