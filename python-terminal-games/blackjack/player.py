"""Player state and round record for Blackjack."""

from dataclasses import dataclass, field

from blackjack.hand import Hand


@dataclass
class Player:
    """A player name, current hand, and cumulative win/loss record."""

    name: str
    hand: Hand = field(default_factory=Hand)
    wins: int = 0
    losses: int = 0

    def record_result(self, outcome: str) -> None:
        """Record a win or loss; a push leaves the record unchanged."""
        # TODO: Validate and record the completed round outcome.
        raise NotImplementedError
