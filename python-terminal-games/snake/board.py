"""Board dimensions and coordinate-boundary rules for Snake."""

from dataclasses import dataclass

Coordinate = tuple[int, int]
"""An x/y coordinate, with the origin at the board's upper-left corner."""


@dataclass(frozen=True)
class Board:
    """A rectangular board whose valid coordinates start at (0, 0)."""

    width: int
    height: int

    def __post_init__(self) -> None:
        """Validate the board dimensions.

        Raise ``ValueError`` if either ``width`` or ``height`` is zero or
        negative. Positive dimensions are required for a playable grid.
        """
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Board dimensions must be positive")

    def contains(self, position: Coordinate) -> bool:
        """Return whether ``position`` is a valid zero-based board cell.

        Check that x and y are each at least zero, x is less than ``width``,
        and y is less than ``height``. The upper bounds are exclusive.
        """
        x, y = position
        return 0 <= x < self.width and 0 <= y < self.height