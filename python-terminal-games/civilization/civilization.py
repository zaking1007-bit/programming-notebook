"""Core civilization state and player construction actions."""

from dataclasses import dataclass, field

from civilization.buildings import Building
from civilization.population import Population
from civilization.resources import Resources


@dataclass
class Civilization:
    """The population, resource store, buildings, and survival state."""

    resources: Resources
    population: Population
    buildings: list[Building] = field(default_factory=list)

    def collect_resources(self) -> None:
        """Collect one turn of production from every owned building."""
        # TODO: Ask each building to produce into this civilization's store.
        raise NotImplementedError

    def consume_resources(self) -> None:
        """Apply this turn's population food consumption and starvation."""
        # TODO: Delegate food rules to Population.
        raise NotImplementedError

    def process_growth(self) -> None:
        """Process growth using base housing plus every building's housing."""
        # TODO: Compute capacity and delegate the growth rule to Population.
        raise NotImplementedError

    def construct_building(self, building: Building) -> None:
        """Spend a building cost and add it, or fail without changing state."""
        # TODO: Make construction atomic if resources are insufficient.
        raise NotImplementedError

    @property
    def is_alive(self) -> bool:
        """Return whether at least one resident remains."""
        # TODO: Use the population count to report survival.
        raise NotImplementedError
