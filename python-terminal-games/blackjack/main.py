"""Terminal entry point for Blackjack."""

from collections.abc import Callable
import os
from random import Random
import sys

# When this file is run directly, make its package's parent importable.
if __package__ in (None, ""):
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from blackjack.deck import Card, Deck, Rank, Suit
from blackjack.game import Game, PlayerAction, RoundOutcome
from blackjack.player import Player

SUIT_SYMBOLS = {
    Suit.CLUBS: "♣",
    Suit.DIAMONDS: "♦",
    Suit.HEARTS: "♥",
    Suit.SPADES: "♠",
}


def _style(text: str, color_code: str, enabled: bool) -> str:
    """Add terminal color when enabled, leaving plain output easy to read."""
    if not enabled:
        return text
    return f"\033[{color_code}m{text}\033[0m"


def _card_lines(card: Card | None, use_color: bool) -> list[str]:
    """Draw one card as a compact, aligned box; None represents a hidden card."""
    if card is None:
        return [
            "+--------+",
            "| ?????? |",
            "| ?    ? |",
            "| ?????? |",
            "+--------+",
        ]

    # Use short rank labels so every card fits the same width.
    rank = {
        Rank.ACE: "A",
        Rank.JACK: "J",
        Rank.QUEEN: "Q",
        Rank.KING: "K",
    }.get(card.rank, card.rank.value)
    suit = SUIT_SYMBOLS[card.suit]
    color_code = "31" if card.suit in (Suit.DIAMONDS, Suit.HEARTS) else "36"

    # Keep the suit centered and repeat the rank in the lower-right corner.
    lines = [
        "+--------+",
        f"| {rank:<6} |",
        f"|   {suit}    |",
        f"| {rank:>6} |",
        "+--------+",
    ]
    return [_style(line, color_code, use_color) for line in lines]


def _show_hand(
    label: str,
    player: Player,
    output_fn: Callable[[str], None],
    *,
    hide_hole_card: bool = False,
    use_color: bool = False,
) -> None:
    """Display a participant's cards and total, optionally hiding the dealer."""
    # Hide the dealer's second card until the player's turn has ended.
    cards: list[Card | None] = list(player.hand.cards)
    if hide_hole_card and len(cards) > 1:
        cards[1] = None

    total = "hidden" if hide_hole_card else str(player.hand.value)
    output_fn(_style(f"{label} | total: {total}", "1;37", use_color))

    # Print matching rows side by side to make a hand look like a card table.
    rendered_cards = [_card_lines(card, use_color) for card in cards]
    for row in zip(*rendered_cards):
        output_fn("  " + "  ".join(row))


def run_cli(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Run a text interface while leaving game rules in the game classes."""
    # Keep player records across rounds; each round gets a freshly shuffled deck.
    player = Player("You")
    dealer = Player("Dealer")
    round_number = 1
    use_color = (
        output_fn is print
        and sys.stdout.isatty()
        and os.environ.get("NO_COLOR") is None
        and os.environ.get("TERM") != "dumb"
    )

    while True:
        deck = Deck.standard()
        deck.shuffle(Random())
        game = Game(deck, player, dealer)
        game.start_round()

        # Give each round a clear heading and a hint for the available controls.
        output_fn("")
        output_fn(_style("=" * 42, "1;32", use_color))
        output_fn(_style(f"          BLACKJACK  |  ROUND {round_number}", "1;32", use_color))
        output_fn(_style("=" * 42, "1;32", use_color))
        output_fn("Get as close to 21 as you can without going over.")

        # Show the player's full hand but hide the dealer's second card for now.
        _show_hand("YOUR HAND", player, output_fn, use_color=use_color)
        _show_hand(
            "DEALER",
            dealer,
            output_fn,
            hide_hole_card=True,
            use_color=use_color,
        )
        if player.hand.is_blackjack:
            output_fn(_style("Blackjack!", "1;33", use_color))

        # Ask for decisions until the player stands, reaches 21, or busts.
        while not game.player_turn_complete:
            choice = input_fn("Your move [hit/stand]: ").strip().lower()
            try:
                game.player_action(choice)
            except ValueError as error:
                output_fn(f"Invalid choice: {error} Enter hit or stand.")
                continue

            _show_hand("YOUR HAND", player, output_fn, use_color=use_color)
            if player.hand.is_bust:
                output_fn(_style("BUST! You went over 21.", "1;31", use_color))
            elif player.hand.value == 21:
                output_fn(_style("21! Your turn is over.", "1;33", use_color))

        # The dealer plays by the fixed rule before the final hands are compared.
        game.play_dealer_turn()
        output_fn("")
        output_fn(_style("-" * 42, "1;36", use_color))
        output_fn(_style("                  FINAL HANDS", "1;36", use_color))
        _show_hand("YOU", player, output_fn, use_color=use_color)
        _show_hand("DEALER", dealer, output_fn, use_color=use_color)

        # Settle once so the player's cumulative record stays accurate.
        outcome = game.settle_round()
        messages = {
            RoundOutcome.WIN: "You win!",
            RoundOutcome.LOSS: "You lose.",
            RoundOutcome.PUSH: "Push (tie).",
        }
        outcome_colors = {
            RoundOutcome.WIN: "1;32",
            RoundOutcome.LOSS: "1;31",
            RoundOutcome.PUSH: "1;33",
        }
        output_fn(_style(messages[outcome], outcome_colors[outcome], use_color))
        output_fn(
            f"SESSION RECORD | Wins: {player.wins}  Losses: {player.losses}"
        )

        # Accept common yes/no forms and repeat the prompt on anything else.
        while True:
            replay = input_fn("Play another round? [y/n]: ").strip().lower()
            if replay in ("y", "yes"):
                round_number += 1
                break
            if replay in ("n", "no"):
                output_fn(_style("Thanks for playing!", "1;32", use_color))
                return
            output_fn("Please answer y or n.")


if __name__ == "__main__":
    run_cli()
