const FRAMES = [0, 1, 2, 3];

const file = (name) => `dress/${name}`;

const playing = (name, look) => ({
  file: file(`${name}-0`),
  frames: FRAMES.map((frame) => file(`${name}-${frame}`)),
  ...look,
});

const still = (name, look = {}) => ({ file: file(name), ...look });

const stills = (names, look) =>
  Object.fromEntries(names.map((name) => [`court-${name}`, still(`court-${name}`, look)]));

export const PHNOM_DA_COURT_DRESS = {
  'court-arch-whole': playing('court-arch-whole', { period: 14 }),
  'court-arch-worn': playing('court-arch-worn', { period: 16 }),
  // the last bay under the tower, broken in
  'court-bay': playing('court-bay', { period: 19 }),
  // the paving's grass, in the wind that blows here all the time
  'court-tuft': {
    file: file('court-grass-1-0'),
    frames: [0, 1, 2, 1].map((frame) => file(`court-grass-1-${frame}`)),
    period: 21,
  },
  // it comes back to the causeway once the Yeak is stone again
  'court-heron': {
    file: file('heron-0'),
    frames: [0, 1, 2, 3, 4].map((frame) => file(`heron-${frame}`)),
    period: 6,
    sink: 2,
    bolts: { rests: 2, wings: 2, near: 80, comesBack: 130 },
  },
  'court-vine-a': playing('court-vine-a', { period: 23 }),
  'court-vine-b': playing('court-vine-b', { period: 19 }),
  'court-vine-c': playing('court-vine-c', { period: 27 }),
  // drawn over whoever wades: the Yeak stands behind the lookout
  'court-shears': playing('court-shears', { period: 9, behind: true }),
  'court-outrigger': still('court-outrigger', { behind: true }),
  ...stills(['landing', 'spout', 'niche', 'niche-worn', 'water-steps', 'quoins', 'quoins-high']),
  ...stills(['kerb-step', 'kerb-head', 'band', 'kerb-paving', 'kerb-root', 'kerb-stain']),
  ...stills(['shade-head', 'shade-pedestal', 'shade-paving', 'shade-tower', 'dusk']),
};
