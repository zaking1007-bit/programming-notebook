"""Behavior specifications for building costs and effects."""

import pytest

from civilization.buildings import Building, starter_buildings
from civilization.civilization import Civilization
from civilization.population import Population
from civilization.resources import Resources


def test_starter_catalog_has_four_distinct_roles() -> None:
    """The starter set includes food, wood, stone production, and housing."""
    buildings = starter_buildings()
    assert {building.name for building in buildings} == {
        "Farm",
        "Lumber Camp",
        "Quarry",
        "House",
    }


def test_building_affordability_does_not_spend_resources() -> None:
    """Checking a cost is a query and leaves the resource store alone."""
    farm = Building("Farm", Resources(wood=2), Resources(food=1))
    resources = Resources(wood=3)
    assert farm.can_build(resources)
    assert resources.wood == 3
    assert not farm.can_build(Resources(wood=1))


def test_building_production_changes_only_its_produced_resource() -> None:
    """A building adds its production without replacing other balances."""
    farm = Building("Farm", Resources(), Resources(food=2))
    resources = Resources(food=3, wood=1)
    farm.produce(resources)
    assert resources == Resources(food=5, wood=1)


def test_construction_spends_cost_and_adds_building() -> None:
    """Successful construction charges resources and stores the building."""
    house = Building("House", Resources(wood=2), Resources(), housing=3)
    civilization = Civilization(
        Resources(wood=4), Population(count=2, base_housing=2)
    )
    civilization.construct_building(house)
    assert civilization.resources.wood == 2
    assert civilization.buildings == [house]


def test_failed_construction_changes_neither_resources_nor_buildings() -> None:
    """Unaffordable construction reports an error without partial state changes."""
    house = Building("House", Resources(wood=2), Resources(), housing=3)
    civilization = Civilization(
        Resources(wood=1), Population(count=2, base_housing=2)
    )
    with pytest.raises(ValueError):
        civilization.construct_building(house)
    assert civilization.resources.wood == 1
    assert civilization.buildings == []


def test_owned_building_production_and_housing_are_applied() -> None:
    """Buildings contribute production and housing when owned by a civilization."""
    farm = Building("Farm", Resources(), Resources(food=2))
    house = Building("House", Resources(), Resources(), housing=3)
    civilization = Civilization(
        Resources(), Population(count=2, base_housing=2), [farm, house]
    )
    civilization.collect_resources()
    civilization.process_growth()
    assert civilization.resources.food == 0
    assert civilization.population.count == 3
