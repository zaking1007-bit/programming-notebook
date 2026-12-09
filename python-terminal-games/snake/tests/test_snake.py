"""Behavior specifications for Snake movement and direction rules."""

import pytest

from snake.snake import Direction, Snake


@pytest.mark.parametrize(
    ("direction", "expected_head"),
    [
        (Direction.UP, (2, 1)),
        (Direction.DOWN, (2, 3)),
        (Direction.LEFT, (1, 2)),
        (Direction.RIGHT, (3, 2)),
    ],
)
def test_snake_moves_one_cell_in_each_direction(
    direction: Direction, expected_head: tuple[int, int]
) -> None:
    """Each heading changes the head by exactly one grid cell."""
    snake = Snake([(2, 2), (2, 3)], direction)
    snake.move()
    assert snake.body[0] == expected_head


def test_body_follows_head_and_tail_moves_forward() -> None:
    """A non-growing step shifts each segment into the former segment position."""
    snake = Snake([(2, 2), (1, 2), (1, 3)], Direction.RIGHT)
    snake.move()
    assert snake.body == [(3, 2), (2, 2), (1, 2)]


def test_growth_keeps_the_old_tail_for_one_step() -> None:
    """A growth step adds a head without removing the last body coordinate."""
    snake = Snake([(2, 2), (1, 2)], Direction.RIGHT)
    snake.move(grow=True)
    assert snake.body == [(3, 2), (2, 2), (1, 2)]


@pytest.mark.parametrize(
    ("current", "reverse"),
    [
        (Direction.UP, Direction.DOWN),
        (Direction.DOWN, Direction.UP),
        (Direction.LEFT, Direction.RIGHT),
        (Direction.RIGHT, Direction.LEFT),
    ],
)
def test_direct_reverse_direction_is_rejected(
    current: Direction, reverse: Direction
) -> None:
    """The snake cannot turn directly into its own neck."""
    snake = Snake([(2, 2), (1, 2)], current)
    with pytest.raises(ValueError):
        snake.change_direction(reverse)
    assert snake.direction is current


def test_non_reverse_direction_change_is_accepted() -> None:
    """A perpendicular turn updates the current heading."""
    snake = Snake([(2, 2), (1, 2)], Direction.RIGHT)
    snake.change_direction(Direction.UP)
    assert snake.direction is Direction.UP


def test_self_collision_ignores_head_but_detects_overlap() -> None:
    """A normal body is safe; a head repeated later in the body collides."""
    assert not Snake([(2, 2), (1, 2)], Direction.RIGHT).collides_with_self()
    assert Snake([(2, 2), (1, 2), (2, 2)], Direction.RIGHT).collides_with_self()
