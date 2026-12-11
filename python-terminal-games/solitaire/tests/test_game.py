from random import Random

import pytest

from solitaire.card import Card, Rank, Suit
from solitaire.game import Game


def card(rank: Rank, suit: Suit, face_up: bool = True) -> Card:
    return Card(rank, suit, face_up)


def clear_board(game: Game) -> None:
    game.stock.clear()
    game.waste.clear()
    game.foundations = [[] for _ in Suit]
    game.tableau = [[] for _ in range(7)]
    game.score = 0
    game.moves = 0
    game._undo_stack.clear()


def test_initial_deal_has_seven_columns_and_stock_of_24() -> None:
    game = Game(rng=Random(5))
    assert [len(column) for column in game.tableau] == [1, 2, 3, 4, 5, 6, 7]
    assert sum(card.face_up for column in game.tableau for card in column) == 7
    assert all(column[-1].face_up for column in game.tableau)
    assert all(not card.face_up for column in game.tableau for card in column[:-1])
    assert len(game.stock) == 24
    assert len(game.waste) == 0
    assert sum(map(len, game.foundations)) == 0


def test_initial_deal_contains_each_card_exactly_once() -> None:
    game = Game(rng=Random(1))
    cards = game.stock + game.waste + [c for p in game.foundations for c in p]
    cards += [c for p in game.tableau for c in p]
    assert len(cards) == 52
    assert len({(c.rank, c.suit) for c in cards}) == 52


def test_draw_three_then_recycle_and_undo_both_actions() -> None:
    game = Game(rng=Random(3))
    game.draw()
    assert len(game.stock) == 21
    assert len(game.waste) == 3
    assert all(card.face_up for card in game.waste)
    game.undo()
    assert len(game.stock) == 24
    assert not game.waste
    game.stock.clear()
    game.waste = [card(Rank.TWO, Suit.CLUBS), card(Rank.THREE, Suit.HEARTS)]
    game.draw()
    assert [c.rank for c in game.stock] == [Rank.THREE, Rank.TWO]
    assert not game.waste
    assert not any(c.face_up for c in game.stock)
    game.undo()
    assert [c.rank for c in game.waste] == [Rank.TWO, Rank.THREE]
    assert not game.stock


def test_draw_one_mode_and_invalid_modes() -> None:
    game = Game(rng=Random(9), draw_count=1)
    game.draw()
    assert len(game.waste) == 1
    game.set_draw_count(3)
    game.draw()
    assert len(game.waste) == 4
    with pytest.raises(ValueError, match="either 1 or 3"):
        game.set_draw_count(2)
    with pytest.raises(ValueError, match="either 1 or 3"):
        Game(draw_count=2)


def test_last_stock_draw_reports_the_number_actually_drawn() -> None:
    game = Game(rng=Random(8))
    game.stock = [card(Rank.ACE, Suit.HEARTS, False)]
    game.waste = [
        card(Rank.TWO, Suit.CLUBS),
        card(Rank.THREE, Suit.DIAMONDS),
        card(Rank.FOUR, Suit.SPADES),
    ]
    assert game.draw() == "Drew 1 card(s)."
    assert len(game.waste) == 4


def test_empty_stock_and_waste_cannot_be_drawn() -> None:
    game = Game()
    clear_board(game)
    with pytest.raises(ValueError, match="no cards left"):
        game.draw()
    assert game.moves == 0
    assert not game.undo_available


def test_tableau_accepts_descending_alternating_color_and_rejects_bad_moves() -> None:
    game = Game()
    clear_board(game)
    game.tableau[0] = [card(Rank.EIGHT, Suit.HEARTS)]
    game.tableau[1] = [card(Rank.SEVEN, Suit.SPADES)]
    game.move("t2", "t1")
    assert [c.rank for c in game.tableau[0]] == [Rank.EIGHT, Rank.SEVEN]

    game.tableau[2] = [card(Rank.SEVEN, Suit.HEARTS)]
    with pytest.raises(ValueError, match="opposite color"):
        game.move("t3", "t1")
    game.tableau[3] = [card(Rank.FIVE, Suit.CLUBS)]
    with pytest.raises(ValueError, match="opposite color"):
        game.move("t4", "t1")


def test_only_king_can_move_to_an_empty_tableau() -> None:
    game = Game()
    clear_board(game)
    game.tableau[0] = [card(Rank.QUEEN, Suit.HEARTS)]
    with pytest.raises(ValueError, match="Only a King"):
        game.move("t1", "t2")
    game.tableau[0] = [card(Rank.KING, Suit.HEARTS)]
    game.move("t1", "t2")
    assert game.tableau[1][-1].rank is Rank.KING


def test_valid_face_up_sequence_moves_as_one_unit() -> None:
    game = Game()
    clear_board(game)
    game.tableau[0] = [
        card(Rank.NINE, Suit.SPADES),
        card(Rank.EIGHT, Suit.HEARTS),
        card(Rank.SEVEN, Suit.CLUBS),
    ]
    game.tableau[1] = [card(Rank.TEN, Suit.DIAMONDS)]
    game.move("t1", "t2", 3)
    assert [c.rank for c in game.tableau[1]] == [
        Rank.TEN,
        Rank.NINE,
        Rank.EIGHT,
        Rank.SEVEN,
    ]
    assert not game.tableau[0]


def test_invalid_or_face_down_sequences_are_rejected_without_state_change() -> None:
    game = Game()
    clear_board(game)
    game.tableau[0] = [
        card(Rank.NINE, Suit.SPADES),
        card(Rank.EIGHT, Suit.CLUBS),
    ]
    game.tableau[1] = [card(Rank.TEN, Suit.HEARTS)]
    with pytest.raises(ValueError, match="sequence"):
        game.move("t1", "t2", 2)
    game.tableau[0] = [card(Rank.NINE, Suit.SPADES, False)]
    with pytest.raises(ValueError, match="face-up"):
        game.move("t1", "t2")
    assert game.moves == 0


def test_waste_and_foundation_move_rules_and_scoring() -> None:
    game = Game()
    clear_board(game)
    game.waste = [card(Rank.ACE, Suit.SPADES)]
    game.move("w", "f1")
    assert game.foundations[0][-1].rank is Rank.ACE
    assert game.score == 10
    game.waste = [card(Rank.TWO, Suit.SPADES)]
    game.move("w", "f1")
    assert game.foundations[0][-1].rank is Rank.TWO
    assert game.score == 20
    game.tableau[0] = [card(Rank.THREE, Suit.HEARTS)]
    game.move("f1", "t1")
    assert game.tableau[0][-1].rank is Rank.TWO
    assert game.score == 5


def test_foundations_require_ace_then_ascending_same_suit() -> None:
    game = Game()
    clear_board(game)
    game.waste = [card(Rank.TWO, Suit.HEARTS)]
    with pytest.raises(ValueError, match="start with an Ace"):
        game.move("w", "f1")
    game.waste = [card(Rank.ACE, Suit.HEARTS)]
    game.move("w", "f1")
    game.waste = [card(Rank.TWO, Suit.CLUBS)]
    with pytest.raises(ValueError, match="same suit"):
        game.move("w", "f1")
    game.waste = [card(Rank.TWO, Suit.HEARTS)]
    game.move("w", "f1")


def test_a_suit_cannot_start_a_second_foundation() -> None:
    game = Game()
    clear_board(game)
    game.waste = [card(Rank.ACE, Suit.HEARTS)]
    game.move("w", "f1")
    game.waste = [card(Rank.ACE, Suit.HEARTS)]
    with pytest.raises(ValueError, match="only one foundation"):
        game.move("w", "f2")


def test_exposed_card_flips_scores_and_undo_restores_it() -> None:
    game = Game()
    clear_board(game)
    game.tableau[0] = [
        card(Rank.TEN, Suit.CLUBS, False),
        card(Rank.JACK, Suit.HEARTS),
    ]
    game.tableau[1] = [card(Rank.QUEEN, Suit.SPADES)]
    game.move("t1", "t2")
    assert game.tableau[0][0].face_up
    assert game.score == 5
    assert game.moves == 1
    game.undo()
    assert len(game.tableau[0]) == 2
    assert not game.tableau[0][0].face_up
    assert game.score == 0
    assert game.moves == 0


def test_move_to_foundation_scores_and_undo_restores_piles() -> None:
    game = Game()
    clear_board(game)
    game.tableau[0] = [card(Rank.ACE, Suit.DIAMONDS)]
    game.move("t1", "f1")
    assert game.score == 10
    assert game.moves == 1
    game.undo()
    assert game.tableau[0][0].rank is Rank.ACE
    assert not game.foundations[0]
    assert game.score == 0
    assert game.moves == 0


def test_invalid_move_does_not_create_undo_entry_or_change_score() -> None:
    game = Game()
    clear_board(game)
    game.tableau[0] = [card(Rank.FIVE, Suit.HEARTS)]
    with pytest.raises(ValueError, match="King"):
        game.move("t1", "t2")
    assert game.score == 0
    assert game.moves == 0
    assert not game.undo_available


def test_restart_restores_same_deal_and_clears_undo_history() -> None:
    game = Game(rng=Random(42))
    initial = [[(c.rank, c.suit, c.face_up) for c in p] for p in game.tableau]
    stock = [(c.rank, c.suit) for c in game.stock]
    game.draw()
    game.restart()
    assert [[(c.rank, c.suit, c.face_up) for c in p] for p in game.tableau] == initial
    assert [(c.rank, c.suit) for c in game.stock] == stock
    assert not game.waste
    assert game.score == game.moves == 0
    assert not game.undo_available


def test_new_game_preserves_draw_mode_and_restarts_score() -> None:
    game = Game(rng=Random(10), draw_count=1)
    initial = [(c.rank, c.suit) for c in game.stock]
    game.draw()
    game.new_game()
    assert game.draw_count == 1
    assert game.score == game.moves == 0
    assert not game.waste
    assert len(game.stock) == 24
    assert [(c.rank, c.suit) for c in game.stock] != initial


def test_win_detection_when_last_card_moves_home() -> None:
    game = Game()
    clear_board(game)
    for suit in Suit:
        game.foundations[list(Suit).index(suit)] = [
            card(rank, suit) for rank in Rank if rank is not Rank.KING
        ]
    game.tableau = [[card(Rank.KING, suit)] for suit in Suit]
    assert not game.is_won
    for index, suit in enumerate(Suit):
        result = game.move(f"t{index + 1}", f"f{list(Suit).index(suit) + 1}")
    assert game.is_won
    assert "won" in result.lower()
    with pytest.raises(ValueError, match="already won"):
        game.draw()


def test_auto_move_finds_an_available_foundation_move() -> None:
    game = Game()
    clear_board(game)
    game.tableau[0] = [card(Rank.ACE, Suit.CLUBS)]
    assert game.auto_move() == "Moved A♣ to f1."
    assert game.foundations[0][0].rank is Rank.ACE
    with pytest.raises(ValueError, match="No available card"):
        game.auto_move()


def test_pile_names_and_invalid_piles() -> None:
    game = Game()
    with pytest.raises(ValueError, match="Unknown pile"):
        game.move("t8", "t1")
    with pytest.raises(ValueError, match="Draw from the stock"):
        game.move("stock", "t1")
    with pytest.raises(ValueError, match="only move to"):
        game.move("w", "w")
