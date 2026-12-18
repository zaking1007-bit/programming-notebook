"""Food location and spawn selection for Snake."""

from random import Random

from snake.board import Board, Coordinate
from snake.snake import Snake


class Food:
    """Namespace for the food-placement operation."""

    @staticmethod
    def spawn(
        board: Board, occupied: Snake | list[Coordinate], rng: Random
    ) -> Coordinate:
        """Choose an unoccupied cell using the supplied random generator.

        If ``occupied`` is a ``Snake``, use its body coordinates; otherwise use
        the supplied list. Build the in-bounds cells not in that occupied set,
        then choose one with ``rng``. Raise ``ValueError`` when there are no
        free cells, rather than retrying indefinitely.
        """
        occupied_positions = (
            occupied.body if isinstance(occupied, Snake) else occupied
        )
        candidates = [
            (x, y)
            for x in range(board.width)
            for y in range(board.height)
            if (x, y) not in occupied_positions
        ]
        if not candidates:
            raise ValueError("No free cells available for food")

        return rng.choice(candidates)
