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
        # Clear the previous round while keeping the player's running record.
        self.player.hand.cards.clear()
        self.dealer.hand.cards.clear()
        self.player_turn_complete = False
        self.round_complete = False

        # Deal one card to each participant twice, starting with the player.
        self.player.hand.add_card(self.deck.draw())
        self.dealer.hand.add_card(self.deck.draw())
        self.player.hand.add_card(self.deck.draw())
        self.dealer.hand.add_card(self.deck.draw())

        # No further player decisions are needed when either side has Blackjack.
        if self.player.hand.is_blackjack or self.dealer.hand.is_blackjack:
            self.player_turn_complete = True

    def player_action(self, action: PlayerAction | str) -> None:
        """Apply hit or stand; reject invalid or out-of-turn actions."""
        # A completed turn or round must not accept another player decision.
        if self.player_turn_complete or self.round_complete:
            raise ValueError("The player's turn is already complete.")

        # Accept the enum or its lowercase text form for easy CLI use.
        try:
            selected_action = (
                action if isinstance(action, PlayerAction) else PlayerAction(action.lower())
            )
        except (AttributeError, ValueError):
            raise ValueError(f"Unknown player action: {action!r}") from None

        # Standing ends the turn without changing the hand.
        if selected_action is PlayerAction.STAND:
            self.player_turn_complete = True
            return

        # A hit draws one card; 21 or a bust ends the turn automatically.
        self.player.hand.add_card(self.deck.draw())
        if self.player.hand.value >= 21:
            self.player_turn_complete = True

    def play_dealer_turn(self) -> None:
        """Draw for the dealer until the total is at least 17."""
        # A player bust already decides the round, so the dealer need not draw.
        if self.player.hand.is_bust:
            return

        # The adjusted hand value makes a soft 17 count as 17 and stand.
        while self.dealer.hand.value < 17:
            self.dealer.hand.add_card(self.deck.draw())

    def determine_outcome(self) -> RoundOutcome:
        """Compare hands and return the player's win, loss, or push."""
        player_hand = self.player.hand
        dealer_hand = self.dealer.hand

        # A player bust loses even if the dealer also busts.
        if player_hand.is_bust:
            return RoundOutcome.LOSS
        if dealer_hand.is_bust:
            return RoundOutcome.WIN

        # A natural Blackjack beats any non-natural 21; two naturals push.
        if player_hand.is_blackjack and dealer_hand.is_blackjack:
            return RoundOutcome.PUSH
        if player_hand.is_blackjack:
            return RoundOutcome.WIN
        if dealer_hand.is_blackjack:
            return RoundOutcome.LOSS

        # Ordinary hands are decided by their final totals.
        if player_hand.value > dealer_hand.value:
            return RoundOutcome.WIN
        if player_hand.value < dealer_hand.value:
            return RoundOutcome.LOSS
        return RoundOutcome.PUSH

    def settle_round(self) -> RoundOutcome:
        """Complete a round and update the player's record exactly once."""
        # Prevent accidentally counting the same completed hand more than once.
        if self.round_complete:
            raise ValueError("This round has already been settled.")

        # Save the result, update the record, and mark this round as complete.
        outcome = self.determine_outcome()
        self.player.record_result(outcome.value)
        self.round_complete = True
        return outcome
