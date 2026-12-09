# Civilization Simulator

## Overview and rules

Build a small, turn-based civilization management game. The initial rules are
deliberately modest: begin with a population, a food reserve, and housing;
buildings cost resources and can produce resources or housing; each resident
consumes one food each turn. If food is short, the civilization loses one
resident per turn. If food remains after consumption and housing has room, the
population can grow by one, using two food. A population of zero ends the game.

Resources are food, wood, stone, and gold. Keep the requested turn order:
collect building production, consume food, process growth, apply one random
event, then check whether the civilization survives. Tests pass an event
generator or explicit event so event-related results are reproducible.

## Architecture

- `resources.py`: resource quantities and safe resource operations.
- `population.py`: population count, housing limit, starvation, and growth.
- `buildings.py`: building costs, production, and housing effect.
- `civilization.py`: the state being managed and construction/survival rules.
- `events.py`: event descriptions, effects, and injectable random selection.
- `game.py`: turn sequence and game-over handling.
- `main.py`: text input/output only.
- `tests/`: behavior contracts for each part of the simulator.

## Classes and methods to implement

### `resources.py`

- `Resources`: mutable quantities for food, wood, stone, and gold.
- `Resources.add(other)`: add each resource quantity.
- `Resources.can_afford(cost)`: report whether every resource covers its cost.
- `Resources.consume(cost)`: subtract all costs or raise `ValueError` without
  partially spending resources.

### `population.py`

- `Population`: store residents and base housing capacity.
- `Population.consume_food(resources)`: consume one food per resident; if
  insufficient, set food to zero and reduce population by one for the turn.
- `Population.process_growth(resources, housing_capacity)`: add at most one
  resident when two food remain and a housing space is available; spend the
  growth food.

### `buildings.py`

- `Building`: immutable name, resource cost, production, and extra housing.
- `Building.can_build(resources)`: check affordability without changing state.
- `Building.produce(resources)`: add this building's production.
- `starter_buildings()`: return a fresh list of simple Farm, Lumber Camp,
  Quarry, and House building definitions. A Farm produces food; the other
  production buildings produce their named resource; a House adds housing.

### `civilization.py`

- `Civilization`: own resources, population, buildings, and current status.
- `collect_resources()`: apply production from all owned buildings.
- `consume_resources()`: apply the population's food consumption/starvation.
- `process_growth()`: calculate housing from base capacity and buildings,
  then process growth.
- `construct_building(building)`: spend its cost and add it, or report
  insufficient resources without changing state.
- `is_alive`: report whether the civilization has any residents.

### `events.py`

- `Event`: a named resource change and population change.
- `Event.apply(civilization)`: apply its effects to the supplied civilization.
- `EventGenerator`: hold available events and an injected `random.Random`.
- `EventGenerator.next_event()`: select one event deterministically for a
  seeded generator; an empty event list yields no event.
- `starter_events()`: return a fresh set of mild positive and negative events.

### `game.py`

- `Game`: combine a civilization and event generator and count turns.
- `Game.advance_turn()`: follow the documented five-step sequence, increment
  the turn, and expose whether play has ended.

### `main.py`

- `run_cli(input_fn, output_fn)`: show status and accept simple build/continue
  commands. Use game methods rather than duplicating game rules.

## Milestones

1. **Resource ledger** — implement `Resources` and tests in
   `tests/test_resources.py`. Learn dataclasses, mutation, comparisons, and
   atomic validation.
2. **Population rules** — implement consumption and growth in
   `population.py`. Learn branching and invariants. Pass
   `tests/test_population.py`.
3. **Buildings and construction** — implement the building catalog and
   civilization operations. Learn composition and the difference between
   definitions and owned state. Pass `tests/test_buildings.py`.
4. **Events** — apply event effects and inject a seeded random generator.
   Learn dependency injection and reproducible randomness. Pass
   `tests/test_events.py`.
5. **Turns and survival** — implement `Game.advance_turn` in the required
   order. Learn sequencing and game state. Pass `tests/test_game.py`.
6. **Terminal interface** — add prompts and status display to `run_cli`.
   Learn separation of concerns and user input validation.

## Python concepts

Dataclasses, mutable state, lists of objects, resource validation, dependency
injection, seeded randomness, turn sequencing, and test fixtures.

## Run and test

From `python-terminal-games/`, run the completed game with
`python -m civilization.main`. Run its suite with
`python -m pytest civilization/tests`.

## Optional challenges

- Let the player choose an event frequency.
- Add a building upgrade that changes production.
- Add a maximum turn or a simple victory goal.
- Make food consumption configurable after the initial rules are tested.
