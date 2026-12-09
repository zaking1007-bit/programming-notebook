"""Text-based terminal entry point for Snake."""

from collections.abc import Callable


def run_cli(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Run a prompt-based interface without implementing real-time controls."""
    # TODO: Parse a direction or quit command and display the current state.
    raise NotImplementedError


if __name__ == "__main__":
    run_cli()
