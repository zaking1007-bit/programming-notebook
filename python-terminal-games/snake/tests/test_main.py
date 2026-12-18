"""Behavior specifications for the prompt-based Snake interface."""

from snake.main import run_cli


def test_cli_accepts_a_move_and_quit_command() -> None:
    """A direction advances the snake, and q ends the prompt loop."""
    commands = iter(["up", "q"])
    output: list[str] = []

    run_cli(input_fn=lambda _: next(commands), output_fn=output.append)

    assert any("Head: (5, 4)" in line for line in output)
    assert any("Thanks for playing!" in line for line in output)


def test_cli_reports_invalid_input_without_stopping() -> None:
    """An unrecognized command is reported and the next prompt still runs."""
    commands = iter(["north", "q"])
    output: list[str] = []

    run_cli(input_fn=lambda _: next(commands), output_fn=output.append)

    assert "Enter up, down, left, right, or q." in output
    assert any("Thanks for playing!" in line for line in output)
