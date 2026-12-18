# Snake

## Overview and rules

Build classic Snake as turn-based game logic with a simple text interface.
The board is a rectangle of integer coordinates. The snake is an ordered list
of coordinates, with its head first. A step moves one cell in the current
direction; the body follows. Eating food keeps the tail in place for that step,
increases the score by one, and spawns food in an unoccupied cell. Hitting a
wall or the snake's body ends the game. A direct reversal into the neck is an
invalid direction change.

This starter does not draw terminal graphics or read real-time keys. Keep the
logic methods callable one step at a time so a terminal renderer can be added
later.

## Architecture

- `snake.py`: direction, body coordinates, movement, and reversal validation.
- `food.py`: deterministic-testable food placement.
- `board.py`: board dimensions and coordinate bounds.
- `game.py`: steps, collisions, score, game-over state, and restart.
- `main.py`: simple text interface only.
- `tests/`: behavior contracts for movement, food, board, and game flow.

## Classes and methods to implement

### `board.py`

- `Coordinate`: a pair of integer x/y positions.
- `Board`: positive width and height for zero-based positions.
- `Board.__post_init__()`: reject zero or negative dimensions with
  `ValueError`.
- `Board.contains(position)`: return whether a coordinate is within bounds.

### `snake.py`

- `Direction`: the four cardinal directions.
- `Snake`: ordered body coordinates and current direction.
- `Snake.change_direction(direction)`: accept a legal turn and reject direct
  reversal.
- `Snake.move(grow=False)`: move one cell and update the body; preserve the
  tail when `grow` is true.
- `Snake.collides_with_self()`: report whether the head overlaps another
  segment.

### `food.py`

- `Food.spawn(board, occupied, rng)`: choose an unoccupied in-bounds
  coordinate using the injected generator; raise `ValueError` if no cell is
  available.

### `game.py`

- `Game`: compose the board, snake, food position, score, and random generator.
- `Game.step(direction)`: provided as an example of composing the snake and
  food operations for one tick; study it, then implement the other game methods.
- `Game.is_game_over`: report a wall or self collision.
- `Game.restart(initial_snake, initial_food)`: restore a known start state and
  clear the score/game-over state.

### `main.py`

- `run_cli(input_fn, output_fn)`: implemented as a prompt-based interface with
  a text board, direction input, invalid-command feedback, and quit/game-over
  handling. Keep movement rules in the game and snake modules.

## Milestones

1. **Board and coordinates** — implement `Board.contains` and bounds tests.
   Learn tuples, coordinate conventions, and boundary conditions. Pass
   `tests/test_board.py`.
2. **Snake movement** — implement direction changes, body following, growth,
   and self-collision in `snake.py`. Learn list updates and invariants. Pass
   `tests/test_snake.py`.
3. **Food placement** — implement `Food.spawn` with injected randomness and
   the full-board edge case. Learn candidate selection and deterministic
   testing. Pass `tests/test_food.py`.
4. **Game state** — study `Game.step`, then implement game-over detection and
   restart. Learn component interaction and state transitions. Pass
   `tests/test_game.py` after completing the other methods it depends on.
5. **Text interface** — study `run_cli` and its injected input/output
   functions. Learn input/output separation. Add graphics or real-time
   controls only as an optional later challenge.

## Python concepts

Enums, tuple aliases, ordered lists, coordinates, injected randomness,
collision detection, state transitions, and interface separation.

## Run and test

From `python-terminal-games/`, run the completed game with `python -m snake.main`.
Run its suite with `python -m pytest snake/tests`.

## Optional challenges

- Add a win condition when the board fills.
- Let the board wrap at edges as a selectable rule.
- Add high-score persistence using a small text file.
- Add a renderer or keyboard controls after the step-based logic is tested.
