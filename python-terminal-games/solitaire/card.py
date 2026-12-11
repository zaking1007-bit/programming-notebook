"""Playing cards and a standard 52-card deck."""

from dataclasses import dataclass
from enum import Enum, IntEnum
from random import Random


class Suit(Enum):
    """Standard suits, including the symbols used by the terminal renderer."""

    HEARTS = ("Hearts", "♥", "red")
    DIAMONDS = ("Diamonds", "♦", "red")
    CLUBS = ("Clubs", "♣", "black")
    SPADES = ("Spades", "♠", "black")

    def __init__(self, label: str, symbol: str, color: str) -> None:
        self.label = label
        self.symbol = symbol
        self.color = color


class Rank(IntEnum):
    """Card ranks ordered from Ace (1) through King (13)."""

    ACE = 1
    TWO = 2
    THREE = 3
    FOUR = 4
    FIVE = 5
    SIX = 6
    SEVEN = 7
    EIGHT = 8
    NINE = 9
    TEN = 10
    JACK = 11
    QUEEN = 12
    KING = 13

    @property
    def label(self) -> str:
        """Return the rank printed on a card."""
        return {
            Rank.ACE: "A",
            Rank.JACK: "J",
            Rank.QUEEN: "Q",
            Rank.KING: "K",
        }.get(self, str(int(self)))


@dataclass
class Card:
    """A card and its current face-up/face-down state."""

    rank: Rank
    suit: Suit
    face_up: bool = False

    @property
    def color(self) -> str:
        """Return the card's color for tableau rule checks."""
        return self.suit.color

    def __str__(self) -> str:
        return f"{self.rank.label}{self.suit.symbol}"


@dataclass
class Deck:
    """A deck whose first list item is the next card drawn."""

    cards: list[Card]

    @classmethod
    def standard(cls) -> "Deck":
        """Build one card for every rank and suit."""
        return cls([Card(rank, suit) for suit in Suit for rank in Rank])

    def shuffle(self, rng: Random) -> None:
        """Shuffle this deck with the supplied random generator."""
        rng.shuffle(self.cards)

    def draw(self) -> Card:
        """Draw the next card, raising IndexError if the deck is empty."""
        return self.cards.pop(0)
