"""Resource quantities and operations for the civilization simulator."""

from dataclasses import dataclass


@dataclass
class Resources:
    """Counts of the four resources used by the initial game rules."""

    food: int = 0
    wood: int = 0
    stone: int = 0
    gold: int = 0

    def add(self, other: "Resources") -> None:
        """Add each quantity from another resource bundle."""
        # TODO: Add resource-by-resource while preserving both objects.
        raise NotImplementedError

    def can_afford(self, cost: "Resources") -> bool:
        """Return whether every quantity is at least the requested cost."""
        # TODO: Compare all four resource types.
        raise NotImplementedError

    def consume(self, cost: "Resources") -> None:
        """Spend a full cost or raise ValueError without partial changes."""
        # TODO: Validate all quantities before subtracting any of them.
        raise NotImplementedError
