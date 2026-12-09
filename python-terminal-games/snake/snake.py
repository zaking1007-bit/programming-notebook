"""Snake body representation, movement, and direction validation."""

from dataclasses import dataclass
from enum import Enum

from snake.board import Coordinate


class Direction(Enum):
    """The four possible directions of travel."""

    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"


@dataclass
class Snake:
    """An ordered body with its head at index zero."""

    body: list[Coordinate]
    direction: Direction

    def change_direction(self, direction: Direction) -> None:
        """Change direction unless it would reverse directly into the neck."""
        # TODO: Reject the opposite direction and preserve the current heading.
        raise NotImplementedError

    def move(self, grow: bool = False) -> None:
        """Advance one cell and shift the body, optionally retaining the tail."""
        # TODO: Move the head in the current direction and update body segments.
        raise NotImplementedError

    def collides_with_self(self) -> bool:
        """Return whether the head occupies any other body segment."""
        # TODO: Compare the head with the remaining body coordinates.
        raise NotImplementedError
