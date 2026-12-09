"""Behavior specifications for Blackjack round flow and outcomes."""

import pytest

from blackjack.deck import Card, Deck, Rank, Suit
from blackjack.game import Game, PlayerAction, RoundOutcome
from blackjack.hand import Hand
from blackjack.player import Player


def card(rank: Rank) -> Card:
    """Create a deterministic card in the same suit."""
    return Card(rank, Suit.SPADES)


def make_game(player_ranks: list[Rank], dealer_ranks: list[Rank]) -> Game:
    """Build a game with explicit hands and no need for random dealing."""
    return Game(
        Deck(),
        Player("Player", Hand([card(rank) for rank in player_ranks])),
        Player("Dealer", Hand([card(rank) for rank in dealer_ranks])),
    )


def test_start_round_deals_two_cards_to_each_participant() -> None:
    """A new round starts both hands with two cards and leaves cards in the deck."""
    deck = Deck(
        [
            card(Rank.TWO),
            card(Rank.THREE),
            card(Rank.FOUR),
            card(Rank.FIVE),
            card(Rank.SIX),
            card(Rank.SEVEN),
        ]
    )
    game = Game(deck, Player("Player"), Player("Dealer"))
    game.start_round()
    assert len(game.player.hand.cards) == 2
    assert len(game.dealer.hand.cards) == 2
    assert deck.remaining == 2


def test_player_hit_draws_one_card_and_stand_ends_turn() -> None:
    """Hit adds exactly one card; stand marks the player's turn complete."""
    game = Game(
        Deck([card(Rank.TWO), card(Rank.THREE)]),
        Player("Player", Hand([card(Rank.FIVE)])),
        Player("Dealer", Hand([card(Rank.SIX)])),
    )
    game.player_action(PlayerAction.HIT)
    assert len(game.player.hand.cards) == 2
    game.player_action(PlayerAction.STAND)
    assert game.player_turn_complete


@pytest.mark.parametrize("action", ["double", "", "surrender"])
def test_invalid_player_action_is_rejected(action: str) -> None:
    """Only hit and stand are accepted actions."""
    game = make_game([Rank.TEN], [Rank.NINE])
    with pytest.raises(ValueError):
        game.player_action(action)


def test_actions_after_standing_are_rejected() -> None:
    """The player cannot keep drawing once their turn has ended."""
    game = Game(
        Deck([card(Rank.TWO)]),
        Player("Player", Hand([card(Rank.TEN)])),
        Player("Dealer", Hand([card(Rank.NINE)])),
        player_turn_complete=True,
    )
    with pytest.raises(ValueError):
        game.player_action(PlayerAction.HIT)


def test_dealer_draws_until_reaching_at_least_seventeen() -> None:
    """Dealer draws below 17 and stops on a total of 17 or more."""
    game = Game(
        Deck([card(Rank.FIVE), card(Rank.TWO)]),
        Player("Player", Hand([card(Rank.TEN), card(Rank.SEVEN)])),
        Player("Dealer", Hand([card(Rank.TEN), card(Rank.TWO)])),
    )
    game.play_dealer_turn()
    assert game.dealer.hand.value == 17
    assert len(game.dealer.hand.cards) == 3


@pytest.mark.parametrize(
    ("player_ranks", "dealer_ranks", "expected"),
    [
        ([Rank.TEN, Rank.EIGHT], [Rank.TEN, Rank.SEVEN], RoundOutcome.WIN),
        ([Rank.TEN, Rank.SIX], [Rank.TEN, Rank.EIGHT], RoundOutcome.LOSS),
        ([Rank.TEN, Rank.EIGHT], [Rank.NINE, Rank.NINE], RoundOutcome.PUSH),
        ([Rank.TEN, Rank.KING, Rank.FIVE], [Rank.NINE, Rank.SEVEN], RoundOutcome.LOSS),
        ([Rank.NINE, Rank.NINE], [Rank.TEN, Rank.SEVEN, Rank.FIVE], RoundOutcome.WIN),
    ],
)
def test_round_outcome_covers_higher_total_push_and_busts(
    player_ranks: list[Rank], dealer_ranks: list[Rank], expected: RoundOutcome
) -> None:
    """Round comparison handles ordinary totals and either participant busting."""
    assert make_game(player_ranks, dealer_ranks).determine_outcome() is expected


def test_blackjack_beats_a_non_blackjack_21() -> None:
    """A natural two-card 21 beats a 21 made from three cards."""
    game = make_game([Rank.ACE, Rank.KING], [Rank.SEVEN, Rank.SEVEN, Rank.SEVEN])
    assert game.determine_outcome() is RoundOutcome.WIN


def test_two_natural_blackjacks_push() -> None:
    """Both participants receiving a natural Blackjack is a push."""
    game = make_game([Rank.ACE, Rank.KING], [Rank.ACE, Rank.QUEEN])
    assert game.determine_outcome() is RoundOutcome.PUSH


def test_settle_round_updates_record_once() -> None:
    """Repeated settlement must not count the same completed round twice."""
    game = make_game([Rank.TEN, Rank.EIGHT], [Rank.TEN, Rank.SEVEN])
    assert game.settle_round() is RoundOutcome.WIN
    with pytest.raises(ValueError):
        game.settle_round()
    assert game.player.wins == 1
