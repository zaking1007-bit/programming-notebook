(function (root) {
  const destinations = [
    {
      id: 'center-of-universe',
      name: 'Center of the Universe',
      category: 'Landmark',
      address: null,
      coordinates: null,
      admission: { amount: null, currency: 'USD', status: 'unverified' },
      hours: { text: null, status: 'unverified' },
      accessibility: { text: null, status: 'unverified' },
      access: { status: 'unverified', note: 'Confirm the exact public access point before using.' },
      sourceUrl: null,
      reviewedAt: null
    },
    {
      id: 'guthrie-green',
      name: 'Guthrie Green',
      category: 'Public green space',
      address: '111 E Reconciliation Way, Tulsa, OK 74103',
      coordinates: null,
      admission: { amount: 0, currency: 'USD', status: 'verified' },
      hours: { text: 'Daily, 6 a.m.–11 p.m.', status: 'verified' },
      accessibility: { text: null, status: 'unverified' },
      access: { status: 'verified', note: 'Venue is open to the public; follow posted rules and check event conditions.' },
      sourceUrl: 'https://www.guthriegreen.com/visit',
      reviewedAt: '2026-12-08'
    },
    {
      id: 'woody-guthrie-center',
      name: 'Woody Guthrie Center',
      category: 'Museum',
      address: '102 E Reconciliation Way, Tulsa, OK 74103',
      coordinates: null,
      admission: { amount: 12, currency: 'USD', status: 'verified', note: 'Adult ticket price before tax; verify current pricing.' },
      hours: { text: 'Wednesday–Sunday, 10 a.m.–6 p.m.', status: 'verified' },
      accessibility: { text: 'Venue reports accessible public routes; confirm current details with the venue.', status: 'partially-verified' },
      access: { status: 'ticketed', note: 'Admission is required to enter; do not assume indoor access.' },
      sourceUrl: 'https://woodyguthriecenter.org/visit/',
      reviewedAt: '2026-12-08'
    },
    {
      id: 'blue-dome-district',
      name: 'Blue Dome District',
      category: 'District',
      address: null,
      coordinates: null,
      admission: { amount: null, currency: 'USD', status: 'unverified' },
      hours: { text: null, status: 'unverified' },
      accessibility: { text: null, status: 'unverified' },
      access: { status: 'unverified', note: 'Select and verify a specific public stop within the district.' },
      sourceUrl: null,
      reviewedAt: null
    },
    {
      id: 'art-deco-district',
      name: 'Tulsa Art Deco District',
      category: 'District',
      address: null,
      coordinates: null,
      admission: { amount: null, currency: 'USD', status: 'unverified' },
      hours: { text: null, status: 'unverified' },
      accessibility: { text: null, status: 'unverified' },
      access: { status: 'unverified', note: 'Choose and verify a specific public-facing site.' },
      sourceUrl: null,
      reviewedAt: null
    },
    {
      id: 'gathering-place',
      name: 'Gathering Place',
      category: 'Park',
      address: null,
      coordinates: null,
      admission: { amount: null, currency: 'USD', status: 'unverified' },
      hours: { text: null, status: 'unverified' },
      accessibility: { text: null, status: 'unverified' },
      access: { status: 'unverified', note: 'Verify current park hours, access rules, and destination details.' },
      sourceUrl: null,
      reviewedAt: null
    },
    {
      id: 'philbrook-museum',
      name: 'Philbrook Museum of Art',
      category: 'Museum',
      address: null,
      coordinates: null,
      admission: { amount: null, currency: 'USD', status: 'unverified' },
      hours: { text: null, status: 'unverified' },
      accessibility: { text: null, status: 'unverified' },
      access: { status: 'unverified', note: 'Verify current admission, hours, and permitted route areas.' },
      sourceUrl: null,
      reviewedAt: null
    },
    {
      id: 'route-66-landmarks',
      name: 'Tulsa Route 66 landmarks',
      category: 'Historic route',
      address: null,
      coordinates: null,
      admission: { amount: null, currency: 'USD', status: 'unverified' },
      hours: { text: null, status: 'unverified' },
      accessibility: { text: null, status: 'unverified' },
      access: { status: 'unverified', note: 'Choose a specific landmark and verify access before use.' },
      sourceUrl: null,
      reviewedAt: null
    }
  ];

  root.WAYMARK_DESTINATIONS = destinations;
  if (typeof module !== 'undefined' && module.exports) module.exports = destinations;
})(globalThis);
