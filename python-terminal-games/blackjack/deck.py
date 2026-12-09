"""Card and deck types for Blackjack."""

from dataclasses import dataclass, field
from enum import Enum
from random import Random


class Suit(Enum):
    """The four standard playing-card suits."""

    CLUBS = "clubs"
    DIAMONDS = "diamonds"
    HEARTS = "hearts"
    SPADES = "spades"


class Rank(Enum):
    """The thirteen standard playing-card ranks."""

    TWO = "2"
    THREE = "3"
    FOUR = "4"
    FIVE = "5"
    SIX = "6"
    SEVEN = "7"
    EIGHT = "8"
    NINE = "9"
    TEN = "10"
    JACK = "jack"
    QUEEN = "queen"
    KING = "king"
    ACE = "ace"


@dataclass(frozen=True)
class Card:
    """A playing card with an immutable rank and suit."""

    rank: Rank
    suit: Suit

    @property
    def blackjack_value(self) -> int:
        """Return the card's base value, before hand-level Ace adjustments."""
        # TODO: Map number cards, face cards, and Aces to their base values.
        raise NotImplementedError


@dataclass
class Deck:
    """A drawable deck; pass a card list to make deterministic test decks."""

    cards: list[Card] = field(default_factory=list)

    @classmethod
    def standard(cls) -> "Deck":
        """Create a deck containing one card for every rank/suit pair."""
        # TODO: Construct and return the 52 unique cards.
        raise NotImplementedError

    def shuffle(self, rng: Random) -> None:
        """Shuffle this deck using the supplied random generator."""
        # TODO: Use rng so tests and callers can control the shuffle.
        raise NotImplementedError

    def draw(self) -> Card:
        """Remove and return the next card, raising IndexError if empty."""
        # TODO: Define which end of the card list is the top of the deck.
        raise NotImplementedError

    @property
    def remaining(self) -> int:
        """Return the number of cards that have not been drawn."""
        # TODO: Report the current deck size.
        raise NotImplementedError
