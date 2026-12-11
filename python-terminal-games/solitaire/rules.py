"""Pure validators for Klondike tableau and foundation placement."""

from collections.abc import Sequence

from solitaire.card import Card, Rank


def follows_tableau(upper: Card, lower: Card) -> bool:
    """Whether a lower card can be placed under an upper tableau card."""
    return int(upper.rank) == int(lower.rank) + 1 and upper.color != lower.color


def validate_tableau_sequence(cards: Sequence[Card]) -> None:
    """Require a face-up, descending, alternating-color sequence."""
    if not cards or not cards[0].face_up or any(not card.face_up for card in cards):
        raise ValueError("Only a face-up tableau sequence can be moved.")
    if any(not follows_tableau(upper, lower) for upper, lower in zip(cards, cards[1:])):
        raise ValueError("That tableau sequence is not in descending alternating order.")


def validate_tableau_placement(moving: Card, target: Sequence[Card]) -> None:
    """Validate a card placed on a tableau column."""
    if not target:
        if moving.rank is not Rank.KING:
            raise ValueError("Only a King can fill an empty tableau column.")
    elif not follows_tableau(target[-1], moving):
        raise ValueError("Place a card one rank lower and the opposite color.")


def validate_foundation_placement(
    moving: Card,
    target: Sequence[Card],
    suit_already_started: bool,
) -> None:
    """Validate a card placed on a same-suit ascending foundation."""
    if not target:
        if moving.rank is not Rank.ACE:
            raise ValueError("A foundation must start with an Ace.")
        if suit_already_started:
            raise ValueError("Each suit can have only one foundation pile.")
    elif moving.suit is not target[-1].suit or int(moving.rank) != int(target[-1].rank) + 1:
        raise ValueError("Foundations build upward by one, in the same suit.")
