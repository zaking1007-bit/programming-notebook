"""Blackjack round rules, independent of terminal input and output."""

from dataclasses import dataclass
from enum import Enum

from blackjack.deck import Deck
from blackjack.player import Player


class PlayerAction(Enum):
    """Actions accepted during the player's turn."""

    HIT = "hit"
    STAND = "stand"


class RoundOutcome(Enum):
    """Possible results for the player in one round."""

    WIN = "win"
    LOSS = "loss"
    PUSH = "push"


@dataclass
class Game:
    """Coordinate one Blackjack round and retain the player's record."""

    deck: Deck
    player: Player
    dealer: Player
    player_turn_complete: bool = False
    round_complete: bool = False

    def start_round(self) -> None:
        """Prepare hands and deal two cards to the player and dealer."""
        # TODO: Reset round state and deal in a documented order.
        raise NotImplementedError

    def player_action(self, action: PlayerAction | str) -> None:
        """Apply hit or stand; reject invalid or out-of-turn actions."""
        # TODO: Validate the action and enforce turn and bust rules.
        raise NotImplementedError

    def play_dealer_turn(self) -> None:
        """Draw for the dealer until the total is at least 17."""
        # TODO: Stop drawing when the dealer reaches 17, including soft 17.
        raise NotImplementedError

    def determine_outcome(self) -> RoundOutcome:
        """Compare hands and return the player's win, loss, or push."""
        # TODO: Account for busts and natural Blackjack before comparing totals.
        raise NotImplementedError

    def settle_round(self) -> RoundOutcome:
        """Complete a round and update the player's record exactly once."""
        # TODO: Determine the outcome and update wins/losses without counting
        # a push or settling the same round twice.
        raise NotImplementedError
