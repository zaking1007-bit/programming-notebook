"""Behavior specifications for population, food, and housing."""

from civilization.population import Population
from civilization.resources import Resources


def test_population_consumes_one_food_per_resident() -> None:
    """Adequate food is reduced by the number of residents."""
    resources = Resources(food=6)
    Population(count=4, base_housing=5).consume_food(resources)
    assert resources.food == 2


def test_shortage_causes_starvation_and_empties_food() -> None:
    """A food shortage removes one resident and consumes the remaining food."""
    resources = Resources(food=2)
    population = Population(count=4, base_housing=5)
    population.consume_food(resources)
    assert population.count == 3
    assert resources.food == 0


def test_starvation_never_reduces_population_below_zero() -> None:
    """Repeated starvation cannot produce a negative population."""
    population = Population(count=0, base_housing=2)
    population.consume_food(Resources(food=0))
    assert population.count == 0


def test_growth_uses_two_food_when_housing_is_available() -> None:
    """One resident is added and two food are spent when both requirements hold."""
    population = Population(count=2, base_housing=3)
    resources = Resources(food=2)
    population.process_growth(resources, housing_capacity=3)
    assert population.count == 3
    assert resources.food == 0


def test_growth_waits_for_food_or_housing() -> None:
    """Lacking either growth requirement leaves the state unchanged."""
    population = Population(count=2, base_housing=2)
    resources = Resources(food=10)
    population.process_growth(resources, housing_capacity=2)
    assert population.count == 2
    assert resources.food == 10
    population.process_growth(Resources(food=1), housing_capacity=4)
    assert population.count == 2


def test_growth_is_limited_to_one_resident_per_turn() -> None:
    """A large reserve still produces no more than one new resident per call."""
    population = Population(count=1, base_housing=5)
    resources = Resources(food=20)
    population.process_growth(resources, housing_capacity=5)
    assert population.count == 2
    assert resources.food == 18
