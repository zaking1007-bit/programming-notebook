"""Behavior specifications for Snake game steps, collisions, and restart."""

import random

from snake.board import Board
from snake.game import Game
from snake.snake import Direction, Snake


def test_eating_food_grows_snake_and_increases_score() -> None:
    """A food step retains the tail, increments score, and relocates food."""
    game = Game(
        Board(5, 5),
        Snake([(1, 1), (0, 1)], Direction.RIGHT),
        (2, 1),
        random.Random(2),
    )
    assert game.step()
    assert game.score == 1
    assert game.snake.body == [(2, 1), (1, 1), (0, 1)]
    assert game.food not in game.snake.body


def test_non_food_step_moves_without_changing_score() -> None:
    """A regular tick advances the snake and preserves the score."""
    game = Game(
        Board(5, 5),
        Snake([(1, 1)], Direction.RIGHT),
        (4, 4),
        random.Random(2),
    )
    assert not game.step()
    assert game.snake.body[0] == (2, 1)
    assert game.score == 0


def test_wall_collision_sets_game_over() -> None:
    """Moving beyond the final board coordinate ends the game."""
    game = Game(
        Board(3, 3),
        Snake([(2, 1)], Direction.RIGHT),
        (0, 0),
        random.Random(0),
    )
    game.step()
    assert game.is_game_over


def test_self_collision_sets_game_over() -> None:
    """Moving the head into a non-tail segment ends the game."""
    game = Game(
        Board(5, 5),
        Snake([(2, 2), (2, 3), (1, 3), (1, 2), (0, 2)], Direction.LEFT),
        (4, 4),
        random.Random(0),
    )
    game.step()
    assert game.is_game_over


def test_restart_restores_start_state_and_clears_score() -> None:
    """Restart restores the supplied snake and food and resets scoring."""
    game = Game(
        Board(5, 5),
        Snake([(1, 1)], Direction.RIGHT),
        (2, 1),
        random.Random(0),
        score=4,
    )
    start_snake = Snake([(0, 0), (0, 1)], Direction.UP)
    game.restart(start_snake, (4, 4))
    assert game.snake.body == [(0, 0), (0, 1)]
    assert game.food == (4, 4)
    assert game.score == 0
    assert not game.is_game_over
