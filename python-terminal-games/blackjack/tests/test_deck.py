"""Behavior specifications for Blackjack cards and decks."""

import random

import pytest

from blackjack.deck import Card, Deck, Rank, Suit


def test_standard_deck_has_52_unique_cards() -> None:
    """A standard deck has every rank/suit pair exactly once."""
    deck = Deck.standard()
    assert deck.remaining == 52
    assert len({(card.rank, card.suit) for card in deck.cards}) == 52
    assert {card.rank for card in deck.cards} == set(Rank)
    assert {card.suit for card in deck.cards} == set(Suit)


def test_card_values_cover_number_face_and_ace_cards() -> None:
    """Number cards keep their number, face cards are ten, and Ace starts at 11."""
    assert Card(Rank.SEVEN, Suit.CLUBS).blackjack_value == 7
    assert Card(Rank.QUEEN, Suit.HEARTS).blackjack_value == 10
    assert Card(Rank.ACE, Suit.SPADES).blackjack_value == 11


def test_draw_returns_and_removes_the_top_card() -> None:
    """Drawing reduces the remaining count and does not duplicate a card."""
    first = Card(Rank.TWO, Suit.CLUBS)
    second = Card(Rank.THREE, Suit.DIAMONDS)
    deck = Deck([first, second])
    assert deck.draw() is first
    assert deck.remaining == 1


def test_draw_from_empty_deck_raises_index_error() -> None:
    """An exhausted deck reports an explicit error instead of returning a fake card."""
    with pytest.raises(IndexError):
        Deck().draw()


def test_shuffle_is_repeatable_with_the_same_seed() -> None:
    """Injected random generators make shuffling reproducible in tests."""
    cards = Deck.standard().cards
    first, second = Deck(cards.copy()), Deck(cards.copy())
    first.shuffle(random.Random(17))
    second.shuffle(random.Random(17))
    assert first.cards == second.cards
    assert first.cards != cards
