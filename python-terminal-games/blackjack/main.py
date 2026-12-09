"""Terminal entry point for Blackjack."""

from collections.abc import Callable
from random import Random

# When this file is run directly, make its package's parent importable.
if __package__ in (None, ""):
    import sys
    from pathlib import Path

    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from blackjack.deck import Deck
from blackjack.game import Game, PlayerAction, RoundOutcome
from blackjack.player import Player


def _show_hand(label: str, player: Player, output_fn: Callable[[str], None]) -> None:
    """Display every card and the best current total for one participant."""
    cards = ", ".join(str(card) for card in player.hand.cards) or "(no cards)"
    output_fn(f"{label}: {cards} (total: {player.hand.value})")


def run_cli(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Run a text interface while leaving game rules in the game classes."""
    # Keep player records across rounds; each round gets a freshly shuffled deck.
    player = Player("You")
    dealer = Player("Dealer")

    while True:
        deck = Deck.standard()
        deck.shuffle(Random())
        game = Game(deck, player, dealer)
        game.start_round()

        # Show the player's full hand but hide the dealer's second card for now.
        _show_hand("Your hand", player, output_fn)
        output_fn(f"Dealer shows: {dealer.hand.cards[0]} (one card hidden)")

        # Ask for decisions until the player stands, reaches 21, or busts.
        while not game.player_turn_complete:
            choice = input_fn("Choose hit or stand: ").strip().lower()
            try:
                game.player_action(choice)
            except ValueError as error:
                output_fn(f"Invalid choice: {error} Please enter hit or stand.")
                continue

            _show_hand("Your hand", player, output_fn)
            if player.hand.is_bust:
                output_fn("You busted.")
            elif player.hand.value == 21:
                output_fn("You reached 21.")

        # The dealer plays by the fixed rule before the final hands are compared.
        game.play_dealer_turn()
        output_fn("Final hands:")
        _show_hand("You", player, output_fn)
        _show_hand("Dealer", dealer, output_fn)

        # Settle once so the player's cumulative record stays accurate.
        outcome = game.settle_round()
        messages = {
            RoundOutcome.WIN: "You win!",
            RoundOutcome.LOSS: "You lose.",
            RoundOutcome.PUSH: "Push (tie).",
        }
        output_fn(messages[outcome])
        output_fn(f"Record: {player.wins} win(s), {player.losses} loss(es)")

        # Accept common yes/no forms and repeat the prompt on anything else.
        while True:
            replay = input_fn("Play another round? (y/n): ").strip().lower()
            if replay in ("y", "yes"):
                break
            if replay in ("n", "no"):
                output_fn("Thanks for playing!")
                return
            output_fn("Please answer y or n.")


if __name__ == "__main__":
    run_cli()
