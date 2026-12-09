"""Behavior specifications for Blackjack player records."""

import pytest

from blackjack.player import Player


def test_player_starts_with_an_empty_record() -> None:
    """New players have no wins or losses."""
    player = Player("Ada")
    assert player.wins == 0
    assert player.losses == 0
    assert player.hand.cards == []


def test_player_record_tracks_wins_and_losses_but_not_pushes() -> None:
    """Wins and losses accumulate; a push does not change either count."""
    player = Player("Ada")
    player.record_result("win")
    player.record_result("loss")
    player.record_result("push")
    assert (player.wins, player.losses) == (1, 1)


def test_player_rejects_an_unknown_result() -> None:
    """Invalid record values are reported rather than silently ignored."""
    with pytest.raises(ValueError):
        Player("Ada").record_result("draw")
