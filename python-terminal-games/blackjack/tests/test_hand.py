"""Behavior specifications for Blackjack hand totals."""

import pytest

from blackjack.deck import Card, Rank, Suit
from blackjack.hand import Hand


def make_card(rank: Rank) -> Card:
    """Create a deterministic card for hand examples."""
    return Card(rank, Suit.CLUBS)


def test_hand_total_sums_number_and_face_cards() -> None:
    """Ordinary card values add to the expected total."""
    hand = Hand([make_card(Rank.SEVEN), make_card(Rank.KING)])
    assert hand.value == 17


@pytest.mark.parametrize(
    ("ranks", "expected"),
    [
        ([Rank.ACE, Rank.NINE], 20),
        ([Rank.ACE, Rank.ACE, Rank.NINE], 21),
        ([Rank.ACE, Rank.ACE, Rank.NINE, Rank.KING], 21),
    ],
)
def test_aces_adjust_to_avoid_busting(ranks: list[Rank], expected: int) -> None:
    """One or more Aces count as one when counting them as eleven would bust."""
    assert Hand([make_card(rank) for rank in ranks]).value == expected


def test_hand_is_blackjack_only_for_two_card_21() -> None:
    """A three-card 21 is not a natural Blackjack."""
    assert Hand([make_card(Rank.ACE), make_card(Rank.KING)]).is_blackjack
    assert not Hand(
        [make_card(Rank.SEVEN), make_card(Rank.SEVEN), make_card(Rank.SEVEN)]
    ).is_blackjack


def test_hand_detects_bust_after_ace_adjustment() -> None:
    """Aces are adjusted before deciding whether the hand has busted."""
    hand = Hand(
        [make_card(Rank.ACE), make_card(Rank.KING), make_card(Rank.KING)]
    )
    assert hand.value == 21
    assert not hand.is_bust
    hand.add_card(make_card(Rank.FIVE))
    assert hand.is_bust


def test_empty_hand_has_zero_value_and_is_not_blackjack_or_bust() -> None:
    """A fresh hand is a valid zero-total hand."""
    hand = Hand()
    assert hand.value == 0
    assert not hand.is_blackjack
    assert not hand.is_bust
