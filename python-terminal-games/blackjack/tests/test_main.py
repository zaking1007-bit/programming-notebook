"""Behavior specifications for the injectable terminal interface."""

from blackjack.main import run_cli


def test_cli_runs_a_round_and_can_exit_without_terminal_io() -> None:
    """A player can stand, see the result and record, then quit."""
    output: list[str] = []

    def answer_prompt(prompt: str) -> str:
        # Stand during a round and decline the replay prompt.
        return "stand" if prompt.startswith("Choose hit or stand") else "n"

    run_cli(answer_prompt, output.append)

    assert any(line.startswith("Final hands:") for line in output)
    assert any(line.startswith("Record:") for line in output)
    assert output[-1] == "Thanks for playing!"
