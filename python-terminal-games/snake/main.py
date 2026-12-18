"""Text-based terminal entry point for Snake."""

from collections.abc import Callable
from random import Random

from snake.board import Board
from snake.food import Food
from snake.game import Game
from snake.snake import Direction, Snake


def run_cli(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Run Snake through one text prompt per turn.

    Create the board, starting snake, and game; display the current state; then
    repeatedly ask for a direction or quit command. Convert valid direction
    text to ``Direction`` values and pass them to ``Game.step``. Show the score
    and updated board after each turn, report invalid input without advancing
    the game, and stop on quit or game over. Keep rendering and input handling
    here rather than putting terminal I/O into the game logic.
    """
    board = Board(width=10, height=10)
    snake = Snake([(5, 5), (4, 5), (3, 5)], Direction.RIGHT)
    rng = Random()
    game = Game(board, snake, Food.spawn(board, snake, rng), rng)
    directions = {direction.value: direction for direction in Direction}

    def display() -> None:
        """Print the current board, score, and head coordinate."""
        body = set(game.snake.body)
        head = game.snake.body[0]

        output_fn("+" + "-" * board.width + "+")
        # Each row uses y; each cell position is represented as (x, y).
        for y in range(board.height):
            cells = []
            for x in range(board.width):
                position = (x, y)
                if position == head:
                    cells.append("S")
                elif position in body:
                    cells.append("o")
                elif position == game.food:
                    cells.append("*")
                else:
                    cells.append(" ")
            output_fn("|" + "".join(cells) + "|")
        output_fn("+" + "-" * board.width + "+")
        output_fn(f"Score: {game.score}  Head: {head}")

    output_fn("Controls: up, down, left, right; enter q to quit.")
    while True:
        display()
        if game.is_game_over:
            output_fn(f"Game over! Final score: {game.score}")
            return

        command = input_fn("Move: ").strip().lower()
        if command in {"q", "quit"}:
            output_fn(f"Thanks for playing! Final score: {game.score}")
            return

        direction = directions.get(command)
        if direction is None:
            output_fn("Enter up, down, left, right, or q.")
            continue

        # Validate a turn separately so an invalid reversal doesn't move the snake.
        try:
            game.snake.change_direction(direction)
        except ValueError:
            output_fn("The snake cannot reverse direction.")
            continue

        game.step()


if __name__ == "__main__":
    run_cli()
