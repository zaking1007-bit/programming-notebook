"""Building definitions and the starter building catalog."""

from dataclasses import dataclass

from civilization.resources import Resources


@dataclass(frozen=True)
class Building:
    """A buildable definition with cost, per-turn production, and housing."""

    name: str
    cost: Resources
    production: Resources
    housing: int = 0

    def can_build(self, resources: Resources) -> bool:
        """Return whether the supplied resources cover this building's cost."""
        # TODO: Check affordability without spending resources.
        raise NotImplementedError

    def produce(self, resources: Resources) -> None:
        """Add this building's per-turn production to a resource store."""
        # TODO: Apply the production quantities to resources.
        raise NotImplementedError


def starter_buildings() -> list[Building]:
    """Return fresh simple definitions for the initial four building types."""
    # TODO: Define affordable, small costs and effects for each starter building.
    raise NotImplementedError
