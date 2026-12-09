"""Population, housing, growth, and food consumption rules."""

from dataclasses import dataclass

from civilization.resources import Resources


@dataclass
class Population:
    """A resident count and the housing capacity provided outside buildings."""

    count: int
    base_housing: int

    def consume_food(self, resources: Resources) -> None:
        """Consume one food per resident and apply the documented starvation rule."""
        # TODO: If food is insufficient, empty the food reserve and lose one
        # resident for this turn. Do not allow the count below zero.
        raise NotImplementedError

    def process_growth(self, resources: Resources, housing_capacity: int) -> None:
        """Grow by at most one if two food and one available home remain."""
        # TODO: Check food and housing before spending food or adding a resident.
        raise NotImplementedError
