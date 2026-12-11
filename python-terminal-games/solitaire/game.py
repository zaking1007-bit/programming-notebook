"""Klondike setup, move validation, scoring, and undo."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from random import Random
from time import monotonic

from solitaire.card import Card, Deck, Suit
from solitaire.rules import (
    validate_foundation_placement,
    validate_tableau_placement,
    validate_tableau_sequence,
)


@dataclass(frozen=True)
class PileRef:
    """A named pile: stock, waste, one of four foundations, or tableau 1-7."""

    kind: str
    index: int = 0

    @classmethod
    def parse(cls, value: str | PileRef) -> "PileRef":
        """Parse pile names such as ``w``, ``t3`` and ``f1``."""
        if isinstance(value, PileRef):
            return value
        text = value.strip().lower()
        if text in ("w", "waste"):
            return cls("waste")
        if text in ("stock", "s"):
            return cls("stock")
        if len(text) > 1 and text[0] in "tf" and text[1:].isdigit():
            kind = "tableau" if text[0] == "t" else "foundation"
            index = int(text[1:])
            limit = 7 if kind == "tableau" else 4
            if 1 <= index <= limit:
                return cls(kind, index - 1)
        raise ValueError(f"Unknown pile {value!r}. Use w, t1-t7, or f1-f4.")

    def __str__(self) -> str:
        if self.kind == "waste":
            return "w"
        if self.kind == "stock":
            return "stock"
        prefix = {"tableau": "t", "foundation": "f"}[self.kind]
        return f"{prefix}{self.index + 1}"


@dataclass
class _Snapshot:
    stock: list[Card]
    waste: list[Card]
    foundations: list[list[Card]]
    tableau: list[list[Card]]
    score: int
    moves: int


class Game:
    """A complete Klondike game using the standard one- or three-card draw."""

    def __init__(self, rng: Random | None = None, draw_count: int = 3) -> None:
        if draw_count not in (1, 3):
            raise ValueError("Draw count must be either 1 or 3.")
        self.rng = rng or Random()
        self.draw_count = draw_count
        self.stock: list[Card] = []
        self.waste: list[Card] = []
        self.foundations: list[list[Card]] = [[] for _ in Suit]
        self.tableau: list[list[Card]] = [[] for _ in range(7)]
        self.score = 0
        self.moves = 0
        self._undo_stack: list[_Snapshot] = []
        self._started_at = monotonic()
        self._finished_at: float | None = None
        self._deal_new_game()

    def _deal_new_game(self) -> None:
        deck = Deck.standard()
        deck.shuffle(self.rng)
        self.stock = deck.cards
        self.waste = []
        self.foundations = [[] for _ in Suit]
        self.tableau = [[] for _ in range(7)]
        for column, pile in enumerate(self.tableau):
            for card_index in range(column + 1):
                card = self.stock.pop(0)
                card.face_up = card_index == column
                pile.append(card)
        self.score = 0
        self.moves = 0
        self._undo_stack.clear()
        self._started_at = monotonic()
        self._finished_at = None
        self._initial_state = self._snapshot()

    def _snapshot(self) -> _Snapshot:
        return deepcopy(
            _Snapshot(
                self.stock,
                self.waste,
                self.foundations,
                self.tableau,
                self.score,
                self.moves,
            )
        )

    def _restore(self, snapshot: _Snapshot) -> None:
        state = deepcopy(snapshot)
        self.stock = state.stock
        self.waste = state.waste
        self.foundations = state.foundations
        self.tableau = state.tableau
        self.score = state.score
        self.moves = state.moves
        self._finished_at = None

    @property
    def is_won(self) -> bool:
        """Whether all 52 cards have been moved to the foundations."""
        return sum(map(len, self.foundations)) == 52

    @property
    def elapsed_seconds(self) -> int:
        """Whole seconds elapsed in this game, stopping when it is won."""
        end = self._finished_at if self._finished_at is not None else monotonic()
        return max(0, int(end - self._started_at))

    @property
    def undo_available(self) -> bool:
        return bool(self._undo_stack)

    def set_draw_count(self, count: int) -> None:
        """Switch between the standard draw-three and optional draw-one modes."""
        if count not in (1, 3):
            raise ValueError("Draw count must be either 1 or 3.")
        self.draw_count = count

    def draw(self) -> str:
        """Draw from stock, or recycle waste when stock is empty."""
        if self.is_won:
            raise ValueError("The game is already won.")
        if not self.stock and not self.waste:
            raise ValueError("There are no cards left in the stock or waste.")

        self._save_undo()
        if self.stock:
            drawn = min(self.draw_count, len(self.stock))
            for _ in range(drawn):
                card = self.stock.pop()
                card.face_up = True
                self.waste.append(card)
            message = f"Drew {drawn} card(s)."
        else:
            self.stock = list(reversed(self.waste))
            for card in self.stock:
                card.face_up = False
            self.waste.clear()
            message = "Turned the waste over to refill the stock."
        self.moves += 1
        return message

    def move(
        self,
        source: str | PileRef,
        destination: str | PileRef,
        count: int = 1,
    ) -> str:
        """Move a legal card or face-up sequence between piles."""
        src = PileRef.parse(source)
        dst = PileRef.parse(destination)
        if src.kind == "stock":
            raise ValueError("Draw from the stock instead of moving it.")
        if dst.kind in ("stock", "waste"):
            raise ValueError("Cards can only move to a tableau or foundation.")
        if src == dst:
            raise ValueError("Choose two different piles.")
        if self.is_won:
            raise ValueError("The game is already won.")
        if count < 1:
            raise ValueError("Move at least one card.")

        cards = self._source_cards(src, count)
        moving = cards[0]
        if dst.kind == "tableau":
            self._validate_tableau_destination(moving, dst, src)
        else:
            if count != 1:
                raise ValueError("Only one card at a time can go to a foundation.")
            if src.kind == "foundation":
                raise ValueError("A foundation card can only move back to the tableau.")
            self._validate_foundation_destination(moving, dst)

        self._save_undo()
        source_pile = self._pile(src)
        del source_pile[-count:]
        destination_pile = self._pile(dst)
        destination_pile.extend(cards)

        if src.kind == "tableau" and source_pile and not source_pile[-1].face_up:
            source_pile[-1].face_up = True
            self.score += 5
        if dst.kind == "foundation":
            self.score += 10
        elif src.kind == "waste" and dst.kind == "tableau":
            self.score += 5
        elif src.kind == "foundation" and dst.kind == "tableau":
            self.score -= 15
        self.moves += 1
        if self.is_won:
            self._finished_at = monotonic()
            return "You won! All 52 cards are home."
        return f"Moved {moving} to {dst}."

    def _source_cards(self, source: PileRef, count: int) -> list[Card]:
        if source.kind == "waste":
            if count != 1:
                raise ValueError("Only the top waste card can be moved.")
            if not self.waste:
                raise ValueError("The waste pile is empty.")
            return [self.waste[-1]]
        if source.kind == "foundation":
            if count != 1:
                raise ValueError("Only one foundation card can be moved.")
            pile = self.foundations[source.index]
            if not pile:
                raise ValueError(f"{source} is empty.")
            return [pile[-1]]

        pile = self.tableau[source.index]
        if count > len(pile):
            raise ValueError(f"{source} does not contain {count} cards.")
        cards = pile[-count:]
        validate_tableau_sequence(cards)
        return cards

    def _validate_tableau_destination(
        self, moving: Card, destination: PileRef, source: PileRef
    ) -> None:
        if source.kind == "tableau" and source.index == destination.index:
            raise ValueError("Choose a different tableau column.")
        validate_tableau_placement(moving, self.tableau[destination.index])

    def _validate_foundation_destination(
        self, moving: Card, destination: PileRef
    ) -> None:
        target = self.foundations[destination.index]
        validate_foundation_placement(
            moving,
            target,
            any(
                pile and pile[-1].suit is moving.suit
                for pile in self.foundations
            ),
        )

    def _pile(self, ref: PileRef) -> list[Card]:
        if ref.kind == "waste":
            return self.waste
        if ref.kind == "tableau":
            return self.tableau[ref.index]
        if ref.kind == "foundation":
            return self.foundations[ref.index]
        raise ValueError("The stock is not a movable pile.")

    def _save_undo(self) -> None:
        self._undo_stack.append(self._snapshot())

    def undo(self) -> str:
        """Restore the previous move, including score, flips, and card order."""
        if not self._undo_stack:
            raise ValueError("There is no move to undo.")
        self._restore(self._undo_stack.pop())
        return "Undid the last move."

    def restart(self) -> str:
        """Restore the original deal without reshuffling it."""
        self._restore(self._initial_state)
        self._undo_stack.clear()
        self._started_at = monotonic()
        return "Restarted this deal."

    def new_game(self) -> str:
        """Shuffle and deal a new game while keeping the draw mode."""
        self._deal_new_game()
        return "Dealt a new shuffled game."

    def auto_move(self, source: str | PileRef | None = None) -> str:
        """Move one safe, available card to its foundation."""
        candidates: list[PileRef] = []
        if source is not None:
            candidates.append(PileRef.parse(source))
        else:
            if self.waste:
                candidates.append(PileRef("waste"))
            candidates.extend(PileRef("tableau", i) for i in range(7))

        for ref in candidates:
            if ref.kind == "waste":
                pile = self.waste
            elif ref.kind == "tableau":
                pile = self.tableau[ref.index]
            else:
                continue
            if not pile or not pile[-1].face_up:
                continue
            card = pile[-1]
            matching = next(
                (
                    index for index, pile in enumerate(self.foundations)
                    if pile and pile[-1].suit is card.suit
                ),
                None,
            )
            if matching is None:
                matching = next(
                    (index for index, pile in enumerate(self.foundations) if not pile),
                    None,
                )
            if matching is None:
                continue
            foundation = PileRef("foundation", matching)
            try:
                return self.move(ref, foundation)
            except ValueError:
                continue
        raise ValueError("No available card can move to a foundation.")
