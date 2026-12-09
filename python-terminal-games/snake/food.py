"""Food location and spawn selection for Snake."""

from random import Random
from typing import TYPE_CHECKING

from snake.board import Board, Coordinate

if TYPE_CHECKING:
    from snake.snake import Snake


class Food:
    """Namespace for the food-placement operation."""

    @staticmethod
    def spawn(
        board: Board, occupied: "Snake | list[Coordinate]", rng: Random
    ) -> Coordinate:
        """Choose a free board cell or raise ValueError if none is available."""
        # TODO: Exclude every occupied body cell and use the provided rng.
        raise NotImplementedError
