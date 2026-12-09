(function (root) {
  const durationGuidance = new Map([
    [30, [2, 3]],
    [60, [4, 5]],
    [120, [6, 8]],
    [180, [8, 10]],
    [240, [10, 12]]
  ]);

  function suggestedStopRange(durationMinutes) {
    const duration = Number(durationMinutes);
    if (!Number.isFinite(duration)) return null;
    const range = durationGuidance.get(duration);
    return range ? [...range] : null;
  }

  function createCustomDestination(name, existingDestinations) {
    if (typeof name !== 'string' || !name.trim()) {
      throw new TypeError('Destination name must be a non-empty string.');
    }
    if (name.trim().length > 100) {
      throw new RangeError('Destination name cannot exceed 100 characters.');
    }
    if (!Array.isArray(existingDestinations)) {
      throw new TypeError('Existing destinations must be an array.');
    }

    const trimmedName = name.trim();
    if (existingDestinations.some(destination =>
      destination?.name?.toLowerCase() === trimmedName.toLowerCase())) {
      throw new RangeError('That destination already exists.');
    }

    const slug = trimmedName.normalize('NFKD')
      .replace(/\p{M}/gu, '')
      .toLowerCase()
      .replace(/[^\p{L}\p{N}]+/gu, '-')
      .replace(/^-|-$/g, '') || 'place';
    const existingIds = new Set(existingDestinations.map(destination => destination?.id));
    let id = `custom-${slug}`;
    let suffix = 2;
    while (existingIds.has(id)) id = `custom-${slug}-${suffix++}`;

    return {
      id,
      name: trimmedName,
      category: 'Custom place',
      address: null,
      coordinates: null,
      admission: { amount: null, currency: 'USD', status: 'unverified' },
      hours: { text: null, status: 'unverified' },
      accessibility: { text: null, status: 'unverified' },
      access: { status: 'unverified', note: 'User-added place; verify access before using.' },
      sourceUrl: null,
      reviewedAt: null
    };
  }

  function toggleRouteDestination(route, destinationId, selected) {
    if (!Array.isArray(route)) throw new TypeError('Route must be an array.');
    if (typeof destinationId !== 'string' || !destinationId.trim()) {
      throw new TypeError('Destination id must be a non-empty string.');
    }
    if (typeof selected !== 'boolean') throw new TypeError('Selected must be a boolean.');
    if (route.some(stop => !stop || typeof stop !== 'object' ||
        typeof stop.destinationId !== 'string')) {
      throw new TypeError('Every route stop must have a destination id.');
    }

    const firstIndex = route.findIndex(stop => stop.destinationId === destinationId);
    if (selected) {
      if (firstIndex >= 0) {
        return route.filter((stop, index) => stop.destinationId !== destinationId || index === firstIndex);
      }
      return [...route, { destinationId }];
    }
    return route.filter(stop => stop.destinationId !== destinationId);
  }

  function moveRouteStop(route, fromIndex, toIndex) {
    if (!Array.isArray(route)) throw new TypeError('Route must be an array.');
    if (!Number.isInteger(fromIndex) || !Number.isInteger(toIndex) ||
        fromIndex < 0 || fromIndex >= route.length ||
        toIndex < 0 || toIndex >= route.length) {
      throw new RangeError('Route stop indexes must refer to existing stops.');
    }

    const reordered = [...route];
    const [stop] = reordered.splice(fromIndex, 1);
    reordered.splice(toIndex, 0, stop);
    return reordered;
  }

  function evaluateBudget(destinations, budgetLimit) {
    if (!Array.isArray(destinations)) throw new TypeError('Destinations must be an array.');
    if (budgetLimit !== null && (!Number.isFinite(budgetLimit) || budgetLimit < 0)) {
      throw new RangeError('Budget limit must be a non-negative number or null.');
    }
    const budgetCents=budgetLimit===null?null:Math.round(budgetLimit*100);
    if (budgetCents!==null&&!Number.isSafeInteger(budgetCents)) {
      throw new RangeError('Budget limit is too large to calculate safely.');
    }

    let knownCents = 0;
    const unknownCosts = [];
    for (const destination of destinations) {
      const admission = destination?.admission;
      if (admission?.status !== 'verified' || admission.amount === null ||
          admission.currency !== 'USD') {
        unknownCosts.push(destination?.name || 'Unnamed destination');
        continue;
      }
      if (!Number.isFinite(admission.amount) || admission.amount < 0) {
        throw new RangeError(`Admission cost for ${destination.name || 'a destination'} must be non-negative.`);
      }
      const admissionCents=Math.round(admission.amount*100);
      if (!Number.isSafeInteger(admissionCents)||!Number.isSafeInteger(knownCents+admissionCents)) {
        throw new RangeError(`Admission cost for ${destination.name || 'a destination'} is too large to calculate safely.`);
      }
      knownCents+=admissionCents;
    }

    const knownTotal = knownCents / 100;
    const overCents=budgetCents===null?0:Math.max(0,knownCents-budgetCents);
    const amountOverBudget=overCents/100;
    const overBudget=overCents>0;
    return {
      knownTotal,
      budgetLimit,
      overBudget,
      amountOverBudget,
      unknownCosts,
      reviewRequired: unknownCosts.length > 0,
      withinBudget: !overBudget && unknownCosts.length === 0
    };
  }

  const api = {
    suggestedStopRange,
    createCustomDestination,
    toggleRouteDestination,
    moveRouteStop,
    evaluateBudget
  };
  root.WAYMARK_CREATION = api;
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
})(globalThis);
