"""Hand storage and Blackjack hand calculations."""

from dataclasses import dataclass, field

from blackjack.deck import Card, Rank


@dataclass
class Hand:
    """The cards held by one player or dealer."""

    cards: list[Card] = field(default_factory=list)

    def add_card(self, card: Card) -> None:
        """Add one card to this hand."""
        self.cards.append(card)

    @property
    def value(self) -> int:
        """Return the best total, counting Aces as 1 or 11 when appropriate."""
        # Start with every Ace worth 11, the highest possible hand value.
        total = sum(card.blackjack_value for card in self.cards)
        aces = sum(card.rank is Rank.ACE for card in self.cards)

        # Lower Aces one at a time until the hand is safe or no Aces remain.
        while total > 21 and aces:
            total -= 10
            aces -= 1
        return total

    @property
    def is_blackjack(self) -> bool:
        """Return whether this is a two-card 21."""
        return len(self.cards) == 2 and self.value == 21

    @property
    def is_bust(self) -> bool:
        """Return whether this hand's best total exceeds 21."""
        return self.value > 21
