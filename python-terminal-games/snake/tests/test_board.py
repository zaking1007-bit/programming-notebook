"""Behavior specifications for Snake board boundaries."""

import pytest

from snake.board import Board


@pytest.mark.parametrize("position", [(0, 0), (4, 3), (2, 1)])
def test_board_contains_inclusive_valid_coordinates(
    position: tuple[int, int],
) -> None:
    """Coordinates from the origin through the last cell are valid."""
    assert Board(5, 4).contains(position)


@pytest.mark.parametrize("position", [(-1, 0), (0, -1), (5, 0), (0, 4)])
def test_board_rejects_coordinates_outside_each_edge(
    position: tuple[int, int],
) -> None:
    """Negative and width/height coordinates are outside the board."""
    assert not Board(5, 4).contains(position)


@pytest.mark.parametrize(("width", "height"), [(0, 3), (3, 0), (-1, 2)])
def test_non_positive_board_dimensions_are_invalid(width: int, height: int) -> None:
    """A board must have positive dimensions."""
    with pytest.raises(ValueError):
        Board(width, height)
