const test = require('node:test');
const assert = require('node:assert/strict');
global.window = globalThis;
require('../hunts/tulsa.js');
require('../hunts/broken-arrow.js');
const location = require('../domain/location.js');

const hunts = {
  tulsa: globalThis.WAYMARK_HUNTS.tulsa,
  'broken-arrow': globalThis.WAYMARK_HUNT_BROKEN_ARROW
};

test('both city hunts have complete, distinct five-stop story arcs', () => {
  assert.equal(hunts.tulsa.city, 'Tulsa, OK');
  assert.equal(hunts['broken-arrow'].city, 'Broken Arrow, OK');
  assert.notEqual(hunts.tulsa.title, hunts['broken-arrow'].title);

  for (const hunt of Object.values(hunts)) {
    assert.ok(hunt.introduction.length > 200);
    assert.ok(hunt.finale.length > 200);
    assert.equal(hunt.stops.length, 5);
    assert.deepEqual(hunt.stops.map(stop => stop.position), [
      'start',
      'middle',
      'middle',
      'middle',
      'finish'
    ]);

    for (const stop of hunt.stops) {
      assert.ok(stop.scene.length > 100, `${stop.name} needs a story scene`);
      assert.ok(stop.clue);
      assert.ok(stop.answer);
      assert.ok(stop.observation);
      assert.ok(stop.hints.length >= 2);
      assert.ok(Number.isFinite(stop.coordinates.latitude), `${stop.name} needs a latitude`);
      assert.ok(Number.isFinite(stop.coordinates.longitude), `${stop.name} needs a longitude`);
      assert.ok(stop.radiusMeters > 0, `${stop.name} needs an arrival radius`);
    }
  }
});

test('location distance uses geographic distance and arrival includes GPS uncertainty', () => {
  const origin = { latitude: 36.1568902, longitude: -95.9915314 };
  const nearby = { latitude: 36.157, longitude: -95.9915314 };

  assert.ok(Math.abs(location.distanceMeters(origin, nearby) - 12.2) < 1);
  assert.equal(location.isWithinArrivalRadius({ ...origin, accuracy: 10 }, origin, 75), true);
  assert.equal(location.isWithinArrivalRadius({ ...nearby, accuracy: 70 }, origin, 75), false);
  assert.throws(() => location.isWithinArrivalRadius({ ...origin, accuracy: -1 }, origin, 75), TypeError);
  assert.throws(() => location.distanceMeters({ latitude: 91, longitude: 0 }, origin), TypeError);
});
