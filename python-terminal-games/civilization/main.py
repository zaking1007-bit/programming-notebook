"""Terminal entry point for the civilization simulator."""

from collections.abc import Callable


def run_cli(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Run a text interface that calls game methods for all rule changes."""
    # TODO: Display status and accept a small set of player commands.
    raise NotImplementedError


if __name__ == "__main__":
    run_cli()
