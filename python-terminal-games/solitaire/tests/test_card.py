from random import Random

from solitaire.card import Card, Deck, Rank, Suit


def test_standard_deck_has_all_52_unique_rank_suit_pairs() -> None:
    deck = Deck.standard()
    assert len(deck.cards) == 52
    assert len({(card.rank, card.suit) for card in deck.cards}) == 52
    assert {card.suit for card in deck.cards} == set(Suit)
    assert {card.rank for card in deck.cards} == set(Rank)


def test_shuffle_is_seeded_and_changes_the_order() -> None:
    first = Deck.standard()
    second = Deck.standard()
    original = list(first.cards)
    first.shuffle(Random(17))
    second.shuffle(Random(17))
    assert first.cards == second.cards
    assert first.cards != original


def test_card_labels_symbols_and_colors() -> None:
    assert str(Card(Rank.ACE, Suit.HEARTS, True)) == "A♥"
    assert Rank.QUEEN.label == "Q"
    assert Card(Rank.TEN, Suit.DIAMONDS).color == "red"
    assert Card(Rank.KING, Suit.SPADES).color == "black"


def test_deck_draw_removes_the_first_card() -> None:
    deck = Deck([Card(Rank.ACE, Suit.CLUBS), Card(Rank.KING, Suit.HEARTS)])
    assert deck.draw().rank is Rank.ACE
    assert len(deck.cards) == 1
