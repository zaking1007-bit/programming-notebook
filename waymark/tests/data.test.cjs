const test = require('node:test');
const assert = require('node:assert/strict');
const stories = require('../data/stories.js');
const destinations = require('../data/destinations.js');

test('story presets cover the four requested categories with three connected beats', () => {
  const categories = new Set(stories.map(story => story.category));
  assert.deepEqual(categories, new Set([
    'Mystery / Detective',
    'Treasure Hunt',
    'Historical Adventure',
    'Urban Exploration'
  ]));

  for (const story of stories) {
    assert.ok(story.premise);
    assert.ok(story.backstory);
    assert.ok(story.objective);
    assert.ok(story.finale);
    assert.equal(story.beats.length, 3);
  }
});

test('every story beat refers to a known destination', () => {
  const destinationIds = new Set(destinations.map(destination => destination.id));

  for (const story of stories) {
    for (const beat of story.beats) {
      assert.ok(destinationIds.has(beat.destinationId), `${story.id} refers to ${beat.destinationId}`);
      assert.ok(beat.clue);
      assert.ok(beat.answer);
      assert.ok(beat.challenge);
    }
  }
});

test('unverified destinations do not claim unknown costs, hours, coordinates, or access', () => {
  const unverified = destinations.filter(destination => destination.reviewedAt === null);

  assert.ok(unverified.length > 0);
  for (const destination of unverified) {
    assert.equal(destination.coordinates, null, destination.id);
    assert.equal(destination.admission.amount, null, destination.id);
    assert.equal(destination.hours.text, null, destination.id);
    assert.equal(destination.access.status, 'unverified', destination.id);
  }
});

test('verified destinations include a source and review date', () => {
  for (const destination of destinations.filter(item => item.reviewedAt)) {
    assert.match(destination.sourceUrl, /^https:\/\//);
    assert.match(destination.reviewedAt, /^\d{4}-\d{2}-\d{2}$/);
  }
});
