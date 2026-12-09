"""Terminal entry point for Blackjack."""

from collections.abc import Callable


def run_cli(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Run a text interface while leaving game rules in the game classes."""
    # TODO: Create the game, prompt for actions, and display round results.
    # Keep input/output injectable so the interface can be tested.
    raise NotImplementedError


if __name__ == "__main__":
    run_cli()
