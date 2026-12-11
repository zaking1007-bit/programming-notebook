from io import StringIO
from random import Random

from rich.console import Console

from solitaire.game import Game
from solitaire.main import run_cli
from solitaire.render import BoardRenderer
from solitaire.stats import StatsStore


def test_rich_board_displays_cards_controls_and_game_status() -> None:
    output = StringIO()
    console = Console(file=output, force_terminal=False, color_system=None, width=100)
    BoardRenderer(console).render(Game(rng=Random(2)), "Test status")
    rendered = output.getvalue()
    assert "KLONDIKE" in rendered
    assert "STOCK" in rendered
    assert "TABLEAU" in rendered
    assert "♥" in rendered or "♦" in rendered or "♣" in rendered or "♠" in rendered
    assert "Test status" in rendered
    assert "undo" in rendered


def test_cli_accepts_short_quit_and_uses_injected_stats_path(tmp_path) -> None:
    output = StringIO()
    console = Console(file=output, force_terminal=False, color_system=None, width=90)
    run_cli(
        input_fn=lambda _prompt: "q",
        console=console,
        seed=3,
        stats_store=StatsStore(tmp_path / "solitaire.json"),
    )
    assert "KLONDIKE" in output.getvalue()
    assert "Goodbye" in output.getvalue()


def test_help_stays_visible_until_returned_to_game(tmp_path) -> None:
    commands = iter(["h", "", "q"])
    output = StringIO()
    console = Console(file=output, force_terminal=False, color_system=None, width=90)
    run_cli(
        input_fn=lambda _prompt: next(commands),
        console=console,
        seed=3,
        stats_store=StatsStore(tmp_path / "solitaire.json"),
    )
    assert "How to play" in output.getvalue()
    assert "Build tableau columns" in output.getvalue()


def test_stats_store_persists_win_count_and_best_score(tmp_path) -> None:
    store = StatsStore(tmp_path / "record.json")
    assert store.load() == {"wins": 0, "best_score": 0}
    assert store.record_win(100) == {"wins": 1, "best_score": 100}
    assert store.record_win(75) == {"wins": 2, "best_score": 100}
    assert store.load() == {"wins": 2, "best_score": 100}
