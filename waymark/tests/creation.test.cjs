const test = require('node:test');
const assert = require('node:assert/strict');
const {
  suggestedStopRange,
  createCustomDestination,
  toggleRouteDestination,
  moveRouteStop,
  evaluateBudget
} = require('../domain/creation.js');

test('duration guidance follows the configured stop-count ranges', () => {
  assert.deepEqual(suggestedStopRange(30), [2, 3]);
  assert.deepEqual(suggestedStopRange(60), [4, 5]);
  assert.deepEqual(suggestedStopRange(120), [6, 8]);
  assert.deepEqual(suggestedStopRange(180), [8, 10]);
  assert.deepEqual(suggestedStopRange(240), [10, 12]);
  assert.equal(suggestedStopRange(90), null);
  assert.equal(suggestedStopRange('custom'), null);
  assert.equal(suggestedStopRange(Infinity), null);
});

test('custom destinations preserve unknown facts and generate unique ids', () => {
  const existing = [{ id: 'custom-cafe', name: 'Cafe' }];
  const destination = createCustomDestination('  Café  ', existing);

  assert.equal(destination.id, 'custom-cafe-2');
  assert.equal(destination.name, 'Café');
  assert.equal(destination.admission.amount, null);
  assert.equal(destination.admission.status, 'unverified');
  assert.equal(destination.coordinates, null);
  assert.equal(destination.access.status, 'unverified');
  assert.equal(destination.sourceUrl, null);
  assert.equal(existing.length, 1, 'creating a destination must not mutate the catalog');
});

test('custom destination creation rejects invalid and duplicate names', () => {
  assert.throws(() => createCustomDestination('', []), TypeError);
  assert.throws(() => createCustomDestination('   ', []), TypeError);
  assert.throws(() => createCustomDestination('x'.repeat(101), []), RangeError);
  assert.throws(() => createCustomDestination('GUTHRIE GREEN', [
    { id: 'guthrie-green', name: 'Guthrie Green' }
  ]), RangeError);
  assert.throws(() => createCustomDestination('New stop', null), TypeError);
});

test('selecting a destination appends it and deselecting removes it', () => {
  const initial = [{ destinationId: 'guthrie-green', clue: 'Keep this clue.' }];
  const added = toggleRouteDestination(initial, 'center-of-universe', true);

  assert.deepEqual(added.map(stop => stop.destinationId), [
    'guthrie-green',
    'center-of-universe'
  ]);
  assert.deepEqual(initial, [{ destinationId: 'guthrie-green', clue: 'Keep this clue.' }]);
  assert.deepEqual(
    toggleRouteDestination(added, 'guthrie-green', false),
    [{ destinationId: 'center-of-universe' }]
  );
  assert.deepEqual(
    toggleRouteDestination(added, 'center-of-universe', true),
    added,
    'selecting an already-selected destination must not erase its clue or move it'
  );
  assert.equal(toggleRouteDestination(added, 'missing-stop', false).length, added.length);
});

test('route selection validates its inputs and removes duplicate ids safely', () => {
  const duplicate = [
    { destinationId: 'guthrie-green', clue: 'Keep this clue.' },
    { destinationId: 'guthrie-green', clue: 'Duplicate.' }
  ];

  assert.deepEqual(
    toggleRouteDestination(duplicate, 'guthrie-green', true),
    [{ destinationId: 'guthrie-green', clue: 'Keep this clue.' }]
  );
  assert.throws(() => toggleRouteDestination(null, 'guthrie-green', true), TypeError);
  assert.throws(() => toggleRouteDestination([], '', true), TypeError);
  assert.throws(() => toggleRouteDestination([], 'guthrie-green', 'yes'), TypeError);
  assert.throws(() => toggleRouteDestination([null], 'guthrie-green', true), TypeError);
});

test('route reordering returns a new array in the requested order', () => {
  const route = [{ id: 'first' }, { id: 'second' }, { id: 'third' }];
  const reordered = moveRouteStop(route, 0, 2);

  assert.deepEqual(reordered.map(stop => stop.id), ['second', 'third', 'first']);
  assert.deepEqual(route.map(stop => stop.id), ['first', 'second', 'third']);
  assert.deepEqual(moveRouteStop(route, 1, 1), route);
});

test('route reordering rejects indexes that do not identify a stop', () => {
  assert.throws(() => moveRouteStop([{ id: 'only' }], 0, 1), RangeError);
  assert.throws(() => moveRouteStop([], 0, 0), RangeError);
  assert.throws(() => moveRouteStop([{ id: 'only' }], 0.5, 0), RangeError);
  assert.throws(() => moveRouteStop(null, 0, 0), TypeError);
});

test('budget calculation includes verified costs and respects the exact budget boundary', () => {
  const result = evaluateBudget([
    { name: 'Free stop', admission: { amount: 0, currency: 'USD', status: 'verified' } },
    { name: 'Museum', admission: { amount: 12.99, currency: 'USD', status: 'verified' } }
  ], 13);

  assert.equal(result.knownTotal, 12.99);
  assert.equal(result.overBudget, false);
  assert.equal(result.amountOverBudget, 0);
  assert.equal(result.withinBudget, true);
});

test('budget calculation flags even a one-cent overage', () => {
  const result = evaluateBudget([
    { name: 'Ticket', admission: { amount: 15.01, currency: 'USD', status: 'verified' } }
  ], 15);

  assert.equal(result.overBudget, true);
  assert.equal(result.amountOverBudget, 0.01);
  assert.equal(result.withinBudget, false);
});

test('unknown or non-USD prices require review and are never treated as free', () => {
  const result = evaluateBudget([
    { name: 'Known', admission: { amount: 5, currency: 'USD', status: 'verified' } },
    { name: 'Unknown', admission: { amount: null, currency: 'USD', status: 'unverified' } },
    { name: 'Foreign currency', admission: { amount: 4, currency: 'CAD', status: 'verified' } }
  ], 10);

  assert.equal(result.knownTotal, 5);
  assert.deepEqual(result.unknownCosts, ['Unknown', 'Foreign currency']);
  assert.equal(result.reviewRequired, true);
  assert.equal(result.withinBudget, false);
});

test('budget calculation reports known overage even when another price is unknown', () => {
  const result = evaluateBudget([
    { name: 'Ticket', admission: { amount: 16, currency: 'USD', status: 'verified' } },
    { name: 'Unknown stop', admission: { amount: null, currency: 'USD', status: 'unverified' } }
  ], 15);

  assert.equal(result.overBudget, true);
  assert.equal(result.amountOverBudget, 1);
  assert.equal(result.reviewRequired, true);
});

test('budget calculation rejects invalid inputs instead of producing a success-shaped result', () => {
  assert.throws(() => evaluateBudget(null, 15), TypeError);
  assert.throws(() => evaluateBudget([], -1), RangeError);
  assert.throws(() => evaluateBudget([], NaN), RangeError);
  assert.throws(() => evaluateBudget([], Number.MAX_VALUE), RangeError);
  assert.throws(() => evaluateBudget([
    { name: 'Invalid', admission: { amount: -2, currency: 'USD', status: 'verified' } }
  ], 15), RangeError);
  assert.throws(() => evaluateBudget([
    { name: 'Too expensive', admission: { amount: Number.MAX_VALUE, currency: 'USD', status: 'verified' } }
  ], null), RangeError);
});
