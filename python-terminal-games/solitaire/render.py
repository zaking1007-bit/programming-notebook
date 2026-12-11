"""Rich-rendered green-felt Klondike board."""

from __future__ import annotations

from rich import box
from rich.align import Align
from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from solitaire.card import Card
from solitaire.game import Game

FELT = "on #07583f"
CARD_WIDTH = 9


def _blank_card() -> Group:
    return Group(
        Text("┌───────┐", style="bright_white"),
        Text("│       │", style="bright_white"),
        Text("│       │", style="bright_white"),
        Text("│       │", style="bright_white"),
        Text("└───────┘", style="bright_white"),
    )


def _face_down_rows() -> list[Text]:
    return [
        Text(row, style="bold #b6d6ee on #173f68")
        for row in (
        "┌───────┐",
        "│◆◇◆◇◆◇◆│",
        "│◇◆◇◆◇◆◇│",
        "│◆◇◆◇◆◇◆│",
        "└───────┘",
        )
    ]


def _face_up_rows(card: Card) -> list[Text]:
    color = "bright_red" if card.color == "red" else "black"
    rank = card.rank.label
    symbol = card.suit.symbol
    rank_width = 7
    top = f"{rank:<{rank_width}}"
    bottom = f"{rank:>{rank_width}}"
    return [
        Text("┌───────┐", style="bold #fffdf5"),
        Text("│" + top + "│", style=f"bold {color} on #fffdf5"),
        Text("│" + symbol.center(rank_width) + "│", style=f"bold {color} on #fffdf5"),
        Text("│" + bottom + "│", style=f"bold {color} on #fffdf5"),
        Text("└───────┘", style="bold #fffdf5"),
    ]


def render_card(card: Card | None) -> Group:
    """Render a card as a consistent 9-by-5 Unicode card face."""
    if card is None:
        return _blank_card()
    return Group(*(_face_up_rows(card) if card.face_up else _face_down_rows()))


def _pile_table(entries: list[tuple[str, Card | None]]) -> Table:
    table = Table.grid(padding=(0, 1), expand=False)
    for _ in entries:
        table.add_column(width=CARD_WIDTH, no_wrap=True)
    table.add_row(*[Text(label, style="bold bright_white", justify="center") for label, _ in entries])
    table.add_row(*[
        render_card(card) if label else Text(" " * CARD_WIDTH)
        for label, card in entries
    ])
    return table


def _tableau_stack(cards: list[Card]) -> Text:
    result = Text()
    first_row = True
    for index, card in enumerate(cards):
        rows = _face_up_rows(card) if card.face_up else _face_down_rows()
        if card.face_up:
            shown = rows if index == len(cards) - 1 else rows[:2]
        else:
            shown = rows[:1] if index < len(cards) - 1 else rows
        for row in shown:
            if not first_row:
                result.append("\n")
            result.append_text(row)
            first_row = False
    if not cards:
        return Text("       ", style=FELT)
    return result


class BoardRenderer:
    """Render the board and status using Rich."""

    def __init__(self, console: Console | None = None) -> None:
        self.console = console or Console(highlight=False, soft_wrap=False)

    def render(self, game: Game, message: str = "") -> None:
        """Draw the current state without changing the game."""
        self.console.clear()
        title = Text("  KLONDIKE  ", style="bold white on #123b2e")
        stats = Text(
            f"  SCORE  {game.score:>4}     MOVES  {game.moves:>3}     TIME  {self._timer(game.elapsed_seconds)}  ",
            style="bold bright_white",
        )
        self.console.print(Panel(
            Align.center(Group(title, stats)),
            box=box.ROUNDED,
            border_style="bright_white",
            style=FELT,
            padding=(0, 1),
        ))

        upper = [
            ("STOCK", game.stock[-1] if game.stock else None),
            ("WASTE", game.waste[-1] if game.waste else None),
            ("", None),
            *[(f"FND {i + 1}", pile[-1] if pile else None)
              for i, pile in enumerate(game.foundations)],
        ]
        if self.console.width >= 70:
            self.console.print(_pile_table(upper), style=FELT)
        else:
            self.console.print(_pile_table(upper[:2]), style=FELT)
            self.console.print(_pile_table(upper[3:]), style=FELT)

        self.console.print()
        self.console.print(Text("  TABLEAU", style="bold bright_white"))
        labels = [str(i) for i in range(1, 8)]
        chunk_size = 7 if self.console.width >= 70 else 4
        for start in range(0, 7, chunk_size):
            columns = list(range(start, min(start + chunk_size, 7)))
            table = Table.grid(padding=(0, 1), expand=False)
            for _ in columns:
                table.add_column(width=CARD_WIDTH, no_wrap=True)
            table.add_row(*[
                Text(f"  {labels[index]}  ", style="bold bright_white", justify="center")
                for index in columns
            ])
            table.add_row(*[_tableau_stack(game.tableau[index]) for index in columns])
            self.console.print(table, style=FELT)
            if start + chunk_size < 7:
                self.console.print()

        if game.is_won:
            self.console.print(Panel(
                Align.center(Text("✦  YOU WIN!  ✦", style="bold yellow")),
                border_style="yellow",
                style=FELT,
            ))
        controls = (
            "d draw  ·  move t1 t2 [count]  ·  t1 then t2 to select  ·  "
            "f auto-foundation  ·  u undo  ·  r restart  ·  n new  ·  "
            "1/3 draw mode  ·  h help  ·  q quit"
        )
        self.console.print(Panel(
            Group(
                Text(message or "The cards are waiting. Good luck!", style="bold bright_white"),
                Text(controls, style="dim bright_white"),
            ),
            border_style="bright_white",
            style=FELT,
            padding=(0, 1),
        ))

    @staticmethod
    def _timer(seconds: int) -> str:
        minutes, seconds = divmod(seconds, 60)
        hours, minutes = divmod(minutes, 60)
        return f"{hours:02}:{minutes:02}:{seconds:02}" if hours else f"{minutes:02}:{seconds:02}"

    def print_help(self) -> None:
        """Show command syntax and the basic Klondike rules."""
        self.console.print(Panel(
            Text(
                "Commands\n"
                "  d / draw             Draw up to 3 cards (or 1 in draw-one mode).\n"
                "  move w t3            Move the waste top to tableau column 3.\n"
                "  move t2 t5 3         Move 3 cards from column 2 to column 5.\n"
                "  move t4 f4           Move a tableau card to its suit foundation.\n"
                "  t3, then t5          Select a source, then a destination.\n"
                "  f                    Move the selected card (or any available card)\n"
                "                       to its foundation.\n"
                "  u / undo             Undo the last draw or move.\n"
                "  r / restart          Restore the current deal without reshuffling.\n"
                "  n / new              Start a shuffled game (asks before abandoning).\n"
                "  1 / 3                Set draw-one or draw-three mode.\n"
                "  q / quit             Leave the game.\n\n"
                "Build tableau columns downward in alternating colors; only Kings\n"
                "can fill empty columns. Build each foundation upward by suit from Ace.",
                style="white",
            ),
            title="How to play",
            border_style="bright_white",
            style=FELT,
        ))
