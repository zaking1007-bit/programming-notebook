"""Step-based Snake game rules, separate from terminal rendering."""

from dataclasses import dataclass
from random import Random

from snake.board import Board, Coordinate
from snake.food import Food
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
        """Advance one tick and return whether the snake ate food.

        Apply ``direction`` first when one is supplied; an illegal reversal
        raises ``ValueError`` from the snake. Determine whether the next cell
        contains food, move with growth enabled only for an eating step, then
        increment the score and spawn replacement food when food was eaten.
        The caller can check ``is_game_over`` after the step.
        """
        if direction is not None:
            self.snake.change_direction(direction)

        # A position is stored as (x, y), so only one coordinate changes.
        head_x, head_y = self.snake.body[0]
        next_head = {
            Direction.UP: (head_x, head_y - 1),
            Direction.DOWN: (head_x, head_y + 1),
            Direction.LEFT: (head_x - 1, head_y),
            Direction.RIGHT: (head_x + 1, head_y),
        }[self.snake.direction]
        # Check the next cell before moving so the snake grows on the food step.
        ate_food = next_head == self.food

        self.snake.move(grow=ate_food)
        if ate_food:
            self.score += 1
            self.food = Food.spawn(self.board, self.snake, self.rng)

        return ate_food

    @property
    def is_game_over(self) -> bool:
        """Return whether the head is out of bounds or overlaps its body.

        Check the head coordinate with ``board.contains`` and check the snake
        for self-collision. The game is over if either condition is true.
        """
        # The head is the first (x, y) coordinate in the body's ordered list.
        head_position = self.snake.body[0]

        # contains() returns False for negative or past-the-edge coordinates.
        outside_board = not self.board.contains(head_position)
        return outside_board or self.snake.collides_with_self()

    def restart(self, initial_snake: Snake, initial_food: Coordinate) -> None:
        """Restore a supplied starting state and reset the score.

        Replace the current snake and food with the given values and set the
        score to zero. Keep the existing board and random generator.
        """
        # Use the supplied start positions instead of the previous game state.
        self.snake = initial_snake
        self.food = initial_food
        self.score = 0
