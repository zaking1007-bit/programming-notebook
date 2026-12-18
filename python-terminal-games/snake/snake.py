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
        """Update the heading without allowing a direct reversal.

        Treat UP/DOWN and LEFT/RIGHT as opposite pairs. If ``direction`` is the
        opposite of the current heading, raise ``ValueError`` without changing
        ``self.direction``; otherwise, assign the requested direction.
        """
        opposites = {
            Direction.UP: Direction.DOWN,
            Direction.DOWN: Direction.UP,
            Direction.LEFT: Direction.RIGHT,
            Direction.RIGHT: Direction.LEFT,
        }
        if direction is opposites[self.direction]:
            raise ValueError("The snake cannot reverse direction")

        self.direction = direction

    def move(self, grow: bool = False) -> None:
        """Move one cell in the current direction and update the body.

        Convert the heading to a one-cell x/y change (UP decreases y, DOWN
        increases y, LEFT decreases x, and RIGHT increases x). Add the new head
        at index zero. Remove the last coordinate after a normal move; if
        ``grow`` is true, keep the tail so the body gains one segment.
        """
        x, y = self.body[0]
        movement = {
            Direction.UP: (0, -1),
            Direction.DOWN: (0, 1),
            Direction.LEFT: (-1, 0),
            Direction.RIGHT: (1, 0),
        }
        dx, dy = movement[self.direction]

        # Insert a new (x, y) head; the existing segments shift toward the tail.
        self.body.insert(0, (x + dx, y + dy))
        if not grow:
            self.body.pop()

    def collides_with_self(self) -> bool:
        """Check whether the head overlaps another body segment.

        Compare ``self.body[0]`` with ``self.body[1:]``. Return ``True`` if the
        head coordinate appears in the remaining body, and ``False`` otherwise.
        """
        head = self.body[0]
        return head in self.body[1:]
