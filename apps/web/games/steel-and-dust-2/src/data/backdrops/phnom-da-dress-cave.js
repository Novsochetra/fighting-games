const playing = (name, beats, look) => ({
  file: `dress/${name}-0`,
  frames: beats.map((beat) => `dress/${name}-${beat}`),
  ...look,
});

// where the light of the day comes in, and what joins the roof to the floor: all behind the road
const BEHIND = Object.fromEntries(
  ['cave-cell', 'cave-crack-day', 'cave-mouth'].map((name) => [name, { behind: true }]),
);

const PILLARS = Object.fromEntries(
  [0, 2].map((kind) => [`cave-pillar-${kind}`, { behind: true, sink: 4 }]),
);

// moss whose threads stir where the day and its air come in
const MOSSES = Object.fromEntries(
  [0, 1, 2].map((kind) => [
    `cave-green-${kind}`,
    playing(`cave-green-${kind}`, [0, 0, 1], { period: 23 }),
  ]),
);

const SPIRES = Object.fromEntries([0, 2].map((kind) => [`cave-spire-${kind}`, { sink: 2 }]));
const GROWN = Object.fromEntries(
  [
    ['cave-veil', [0, 1, 2, 3, 4, 5, 6]],
    ['cave-foot', [0, 1, 2, 3, 4, 5, 6]],
    ['cave-rust', [0, 1, 2]],
    ['cave-run', [0, 1, 2, 3]],
  ].flatMap(([name, kinds]) => kinds.map((kind) => [`${name}-${kind}`, {}])),
);

const PLAIN = Object.fromEntries(
  [
    ...['cave-roots-1', 'cave-hoist-lip', 'cave-arch', 'cave-hollow', 'cave-end'],
    ...['cave-ledge-0', 'cave-ledge-1', 'cave-boss'],
    ...[0, 1, 2, 3, 4, 5].map((stretch) => `cave-brow-${stretch}`),
    ...['l0', 'l1', 'l2', 'r0', 'r1', 'r2'].map((side) => `cave-knob-${side}`),
  ].map((name) => [name, {}]),
);

const file = (name) => `dress/${name}`;

// what bolts as a hero comes near: a bat lets go of the roof and flies off (the nearer it waits,
// the later it goes), the frog jumps into the water, the gecko runs up the wall
const shy = (frames, period, bolts) => ({
  file: file(frames[0]),
  frames: frames.map(file),
  period,
  bolts,
});
const BAT = [0, 0, 0, 1, 2, 3, 4].map((frame) => `cave-bat-${frame}`);
const batAt = (near) =>
  shy(BAT, 5, { rests: 4, restPeriod: 31, wings: 2, near, speed: 2.4, rise: 0.3, ticks: 150 });

const SHY = {
  'cave-bat-near': batAt(50),
  'cave-bat-mid': batAt(80),
  'cave-bat-far': batAt(110),
  'cave-frog': {
    ...shy(['frog-0', 'frog-1', 'frog-0', 'frog-leap-0', 'frog-leap-1'], 5, {
      rests: 3,
      restPeriod: 17,
      wings: 2,
      near: 64,
      speed: 1.3,
      rise: -0.5,
      ticks: 56,
    }),
    sink: 2,
  },
  'cave-gecko': shy(['cave-gecko-0', 'cave-gecko-0', 'cave-gecko-1', 'cave-gecko-0'], 3, {
    rests: 2,
    restPeriod: 53,
    wings: 2,
    near: 76,
    speed: 0.5,
    rise: 1.9,
    ticks: 90,
  }),
};

export const PHNOM_DA_CAVE_DRESS = {
  ...BEHIND,
  ...PILLARS,
  ...MOSSES,
  ...SPIRES,
  ...GROWN,
  ...SHY,
  ...PLAIN,
  'cave-lizard': playing('cave-gecko', [0, 0, 0, 1, 0, 1, 1, 0], { period: 15 }),
  'cave-cascade': {},
  'cave-chimney': {},
  'cave-hoist-recess': { behind: true, anchor: 'left' },
  'cave-pour': playing('cave-pour', [0, 1, 2, 3], { period: 3, behind: true }),
  'cave-thread': playing('cave-thread', [0, 1, 2, 3], { period: 3, behind: true }),
  'cave-heap': { sink: 2 },
  'cave-slab': {},
  'cave-basin': {},
  'cave-fire': playing('cave-fire', [0, 1, 2, 3], { period: 6, sink: 2, lit: [[20, 30]] }),
  'cave-lamp': playing('cave-lamp', [0, 1, 2, 3], { period: 8, lit: [[13, 6]] }),
  'cave-caps': { sink: 1 },
  'cave-rat': playing('cave-rat', [0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 1], { period: 13 }),
  'cave-rat-off': playing('cave-rat-off', [0, 1, 2, 3, 4, 5, 6], { period: 5 }),
  'cave-weep': playing('cave-weep', [0, 1, 2, 3], { period: 9 }),
  'cave-rift': playing('cave-rift', [0, 1, 2, 3], { period: 7 }),
  'cave-frond-1': { sink: 2 },
  'cave-stalagmites': { sink: 3 },
  'cave-sledge': { sink: 3 },
  'cave-boat': playing('cave-boat', [0, 1, 2, 3], {
    period: 7,
    lit: [
      [21, 19],
      [21, 19],
    ],
  }),
};
