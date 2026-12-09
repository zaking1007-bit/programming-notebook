"""Hand storage and Blackjack hand calculations."""

from dataclasses import dataclass, field

from blackjack.deck import Card


@dataclass
class Hand:
    """The cards held by one player or dealer."""

    cards: list[Card] = field(default_factory=list)

    def add_card(self, card: Card) -> None:
        """Add one card to this hand."""
        # TODO: Append the card without changing its identity.
        raise NotImplementedError

    @property
    def value(self) -> int:
        """Return the best total, counting Aces as 1 or 11 when appropriate."""
        # TODO: Count Aces as 11 first, then reduce them while the hand busts.
        raise NotImplementedError

    @property
    def is_blackjack(self) -> bool:
        """Return whether this is a two-card 21."""
        # TODO: Distinguish a natural Blackjack from a three-card 21.
        raise NotImplementedError

    @property
    def is_bust(self) -> bool:
        """Return whether this hand's best total exceeds 21."""
        # TODO: Use the adjusted hand value.
        raise NotImplementedError
