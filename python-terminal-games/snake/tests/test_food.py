"""Behavior specifications for Snake food placement."""

import random

import pytest

from snake.board import Board
from snake.food import Food


def test_food_spawns_on_board_and_away_from_occupied_cells() -> None:
    """Food is always in bounds and does not overlap the snake."""
    board = Board(4, 3)
    occupied = [(0, 0), (1, 0), (2, 0)]
    food = Food.spawn(board, occupied, random.Random(4))
    assert board.contains(food)
    assert food not in occupied


def test_food_spawn_is_repeatable_with_a_seed() -> None:
    """The same board, occupancy, and seed produce the same food position."""
    board = Board(5, 5)
    occupied = [(2, 2)]
    first = Food.spawn(board, occupied, random.Random(11))
    second = Food.spawn(board, occupied, random.Random(11))
    assert first == second


def test_food_spawn_fails_when_board_has_no_free_cell() -> None:
    """A full board is reported instead of an endless search."""
    board = Board(2, 2)
    occupied = [(0, 0), (0, 1), (1, 0), (1, 1)]
    with pytest.raises(ValueError):
        Food.spawn(board, occupied, random.Random(0))
