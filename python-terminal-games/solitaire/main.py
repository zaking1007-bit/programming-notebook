"""Keyboard-friendly terminal interface for Klondike Solitaire."""

from __future__ import annotations

import argparse
from collections.abc import Callable
from pathlib import Path
from random import Random
import sys

from rich.console import Console

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from solitaire.game import Game, PileRef
from solitaire.render import BoardRenderer
from solitaire.stats import StatsStore

HELP_COMMANDS = {"h", "help", "?"}


def _confirm(input_fn: Callable[[str], str], prompt: str) -> bool:
    try:
        return input_fn(prompt).strip().lower() in ("y", "yes")
    except (EOFError, KeyboardInterrupt):
        return False


def _selection(value: str) -> PileRef | None:
    try:
        pile = PileRef.parse(value)
    except ValueError:
        return None
    return pile if pile.kind in ("waste", "tableau", "foundation") else None


def run_cli(
    input_fn: Callable[[str], str] = input,
    console: Console | None = None,
    *,
    draw_count: int = 3,
    seed: int | None = None,
    stats_store: StatsStore | None = None,
) -> None:
    """Run the interactive game; input may be injected for tests."""
    display = BoardRenderer(console)
    game = Game(rng=Random(seed), draw_count=draw_count)
    stats = stats_store or StatsStore()
    win_recorded = False
    selected: PileRef | None = None
    try:
        record = stats.load()
        message = f"Lifetime wins: {record['wins']}  ·  Best score: {record['best_score']}"
    except RuntimeError as error:
        message = f"Stats unavailable: {error}"

    while True:
        display.render(game, message)
        try:
            command = input_fn("Solitaire › ").strip()
        except EOFError:
            command = "q"
        except KeyboardInterrupt:
            command = "q"
        if not command:
            continue

        parts = command.lower().split()
        verb = parts[0]
        previous_win = game.is_won
        try:
            if verb in ("q", "quit", "exit"):
                display.console.print("Enjoy your break. Goodbye!", style="bold bright_white")
                return
            if verb in HELP_COMMANDS:
                display.print_help()
                message = "Help shown below."
                try:
                    input_fn("Press Enter to return to the game. ")
                except (EOFError, KeyboardInterrupt):
                    return
                continue
            if verb in ("d", "draw"):
                message = game.draw()
                selected = None
            elif verb in ("u", "undo"):
                message = game.undo()
                selected = None
                if not game.is_won:
                    win_recorded = False
            elif verb in ("r", "restart"):
                if game.moves and not _confirm(input_fn, "Restart this deal? [y/N] "):
                    message = "Restart cancelled."
                    continue
                message = game.restart()
                selected = None
                win_recorded = False
            elif verb in ("n", "new"):
                if game.moves and not _confirm(input_fn, "Abandon this game and deal a new one? [y/N] "):
                    message = "New game cancelled."
                    continue
                message = game.new_game()
                selected = None
                win_recorded = False
            elif verb in ("1", "3"):
                game.set_draw_count(int(verb))
                message = f"Draw mode set to {verb} card(s)."
            elif verb in ("f", "auto"):
                message = game.auto_move(selected)
                selected = None
            elif verb == "move":
                if len(parts) not in (3, 4):
                    raise ValueError("Use: move SOURCE DESTINATION [CARD_COUNT]")
                try:
                    count = int(parts[3]) if len(parts) == 4 else 1
                except ValueError:
                    raise ValueError("Card count must be a positive whole number.") from None
                message = game.move(parts[1], parts[2], count)
                selected = None
            else:
                pile = _selection(verb)
                if pile is None:
                    raise ValueError("Unknown command. Type h for controls.")
                if selected is None:
                    selected = pile
                    message = f"Selected {pile}; choose a destination pile."
                elif selected == pile:
                    selected = None
                    message = "Selection cleared."
                else:
                    message = game.move(selected, pile)
                    selected = None

            if game.is_won and not previous_win and not win_recorded:
                try:
                    record = stats.record_win(game.score)
                    message += f"  Lifetime wins: {record['wins']}."
                except RuntimeError as error:
                    message += f"  Stats could not be saved: {error}"
                win_recorded = True
        except ValueError as error:
            message = str(error)


def main() -> None:
    parser = argparse.ArgumentParser(description="Play Klondike Solitaire in your terminal.")
    parser.add_argument("--draw-count", type=int, choices=(1, 3), default=3)
    parser.add_argument("--seed", type=int, help="Use a repeatable shuffle for this session.")
    args = parser.parse_args()
    run_cli(draw_count=args.draw_count, seed=args.seed)


if __name__ == "__main__":
    main()
