"""Behavior specifications for resource accounting."""

import pytest

from civilization.resources import Resources


def test_add_combines_all_resource_types_without_mutating_source() -> None:
    """Resource addition updates the receiver and preserves the other bundle."""
    stored = Resources(food=3, wood=1, stone=4, gold=2)
    incoming = Resources(food=2, wood=3, stone=0, gold=1)
    stored.add(incoming)
    assert stored == Resources(food=5, wood=4, stone=4, gold=3)
    assert incoming == Resources(food=2, wood=3, stone=0, gold=1)


def test_can_afford_checks_every_resource_type() -> None:
    """A shortage of any one resource makes a cost unaffordable."""
    stored = Resources(food=5, wood=3, stone=0, gold=2)
    assert stored.can_afford(Resources(food=5, wood=2, gold=2))
    assert not stored.can_afford(Resources(stone=1))


def test_consume_spends_all_resources_in_cost() -> None:
    """A successful cost subtracts each requested resource."""
    stored = Resources(food=8, wood=5, stone=4, gold=3)
    stored.consume(Resources(food=2, wood=1, stone=3, gold=0))
    assert stored == Resources(food=6, wood=4, stone=1, gold=3)


def test_insufficient_resources_do_not_partially_spend() -> None:
    """A failed cost raises ValueError and leaves every balance unchanged."""
    stored = Resources(food=8, wood=1, stone=4, gold=3)
    before = Resources(food=8, wood=1, stone=4, gold=3)
    with pytest.raises(ValueError):
        stored.consume(Resources(food=2, wood=2, stone=1))
    assert stored == before


def test_negative_cost_is_rejected() -> None:
    """Negative costs are invalid rather than granting resources on spending."""
    with pytest.raises(ValueError):
        Resources(food=2).consume(Resources(food=-1))
