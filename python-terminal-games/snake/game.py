"""Step-based Snake game rules, separate from terminal rendering."""

from dataclasses import dataclass
from random import Random

from snake.board import Board, Coordinate
from snake.snake import Direction, Snake


@dataclass
class Game:
    """The Snake game state and the random source used for new food."""

    board: Board
    snake: Snake
    food: Coordinate
    rng: Random
    score: int = 0

    def step(self, direction: Direction | None = None) -> bool:
        """Advance one tick and return whether the snake ate food."""
        # TODO: Apply a requested legal direction, move, check collision,
        # update score/growth, and spawn replacement food when eaten.
        raise NotImplementedError

    @property
    def is_game_over(self) -> bool:
        """Return whether the snake is outside the board or hits itself."""
        # TODO: Combine board bounds and snake self-collision checks.
        raise NotImplementedError

    def restart(self, initial_snake: Snake, initial_food: Coordinate) -> None:
        """Restore the supplied start state and clear score/game-over state."""
        # TODO: Reset this game without changing its board or random source.
        raise NotImplementedError
