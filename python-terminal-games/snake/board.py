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
        """Reject dimensions that cannot describe a playable grid."""
        # TODO: Raise ValueError unless both dimensions are positive.
        raise NotImplementedError

    def contains(self, position: Coordinate) -> bool:
        """Return whether a coordinate lies inside the board."""
        # TODO: Check both lower and upper bounds.
        raise NotImplementedError
