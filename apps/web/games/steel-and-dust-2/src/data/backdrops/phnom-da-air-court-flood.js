const playing = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

// the rows of the flood as it comes over the causeway: none of this under the first, all of it by the
// second
const RISEN = [160, 151];

const lying = (frames, x, look) => ({ frames, x, onWater: true, shows: RISEN, ...look });

// foam where the risen water breaks on what stands out of it: the landing's post, the pier, the stair
const FROTH = [
  [66, 'froth-20'],
  [86, 'froth-20'],
  [141, 'froth-30'],
  [266, 'froth-30'],
].map(([x, foam], i) =>
  lying(playing(foam), x, { y: -3, period: 6 + (i % 3), phase: i * 5, alpha: 0.75 }),
);

// its lap along the paving's drowned edge, from the pier to the stair, so where the floor ends is
// seen under the fighters' feet all through the flood
const LAP = lying(playing('dress/court-kerb-foam'), 204, { y: -1, period: 10 });

// it turns round the mooring post and the pier's corner, a ring after a ring, and runs off to the
// right of each
const EDDIES = [
  [86, 0],
  [146, 17],
].flatMap(([x, phase]) => [
  lying(playing('ring'), x, { y: 0, period: 11, phase }),
  lying(playing('dress/court-pier-wave'), x + 16, { y: 1, period: 8, phase }),
]);

// what it carries across the court from the left on the water before the fight, [picture, how many
// rows nearer the viewer than its line, speed, every, start]
const CARRIED = [
  ['court-plank-long', 15, 0.42, 1150, 0],
  ['court-pad-torn', 11, 0.36, 1240, 260],
  ['court-basket-adrift', 25, 0.5, 1420, 420],
  ['court-lotus-c', 20, 0.4, 1310, 700],
  ['court-plank-short', 30, 0.55, 990, 610],
  ['court-pad-torn', 22, 0.45, 1090, 880],
];

const carried = CARRIED.map(([picture, nearer, speed, every, start], i) => ({
  frames: [`dress/${picture}`],
  from: -24,
  to: 408,
  speed,
  every,
  start,
  nearer,
  sink: 1,
  bob: 1,
  bobPeriod: 100 + i * 17,
  wake: 16,
  shows: RISEN,
}));

export const FLOOD_WATER = [
  { kind: 'loops', plane: 'front', loops: [LAP, ...EDDIES] },
  { kind: 'swimmers', plane: 'front', swimmers: carried },
  { kind: 'loops', plane: 'front', loops: FROTH },
];

export const FLOOD_FX = [
  ...playing('dress/court-kerb-foam'),
  ...playing('ring'),
  'dress/court-pad-torn',
];
