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
        # Aces start at 11 so the hand can lower them to 1 if it would bust.
        if self.rank is Rank.ACE:
            return 11

        # Face cards all count as 10; number cards use their printed value.
        if self.rank in (Rank.JACK, Rank.QUEEN, Rank.KING):
            return 10
        return int(self.rank.value)

    def __str__(self) -> str:
        """Return a short name suitable for displaying the card to a player."""
        return f"{self.rank.value.title()} of {self.suit.value.title()}"


@dataclass
class Deck:
    """A drawable deck; pass a card list to make deterministic test decks."""

    cards: list[Card] = field(default_factory=list)

    @classmethod
    def standard(cls) -> "Deck":
        """Create a deck containing one card for every rank/suit pair."""
        # Pair every rank with every suit to make one complete 52-card deck.
        return cls([Card(rank, suit) for suit in Suit for rank in Rank])

    def shuffle(self, rng: Random) -> None:
        """Shuffle this deck using the supplied random generator."""
        # Use the caller's generator so a seeded shuffle is repeatable.
        rng.shuffle(self.cards)

    def draw(self) -> Card:
        """Remove and return the next card, raising IndexError if empty."""
        # The first list element is the top; pop naturally raises on an empty deck.
        return self.cards.pop(0)

    @property
    def remaining(self) -> int:
        """Return the number of cards that have not been drawn."""
        return len(self.cards)
