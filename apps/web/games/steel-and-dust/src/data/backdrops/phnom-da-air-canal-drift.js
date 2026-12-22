const dressed = (name, count = 4) =>
  Array.from({ length: count }, (_, frame) => `dress/${name}-${frame}`);

// each is drawn with the V it leaves on the water, whose near arm lies this far under its own line
const V_ROWS = 5;
const LANE = 190;

const DUCKS = {
  frames: dressed('canal-duck'),
  period: 16,
  from: 620,
  to: 60,
  speed: 0.2,
  fade: 0,
  parallax: 0.8,
  row: LANE + V_ROWS,
  followers: [{ frames: dressed('canal-ducklings'), behind: 37, row: LANE, sink: 1, wake: 10 }],
};

const SNAKE = {
  frames: dressed('canal-snake', 3),
  period: 9,
  from: 860,
  to: 420,
  speed: 0.55,
  every: 1300,
  start: 500,
  parallax: 0.8,
  row: LANE + V_ROWS,
};

// a rooster on what is left of somebody's wall, close before the eye and near a silhouette: all of it
// under the ferry's hulls, so it is never seen standing on her deck
const CASTAWAY = {
  frames: dressed('canal-castaway'),
  period: 26,
  from: 1000,
  to: 100,
  speed: 0.25,
  start: -700,
  sink: 3,
  bob: 1,
  parallax: 1.1,
  row: 214,
};

// what the flood carries down past the ferry, in a lane of its own nearer the eye than any hull, so it
// goes by below their waterlines: bits of straw and leaf, a pod, a basket, a bunch of coconuts, a dugout
// awash, dark and lower than the rest so that it is never taken for the ferry's own hull
// (the logs and roofs that strike the deck are the lake's own drift)
const DRIFTING = [
  'straw',
  'canal-basket',
  'leaves',
  'canal-swamped',
  'pod',
  'canal-coconuts',
  'twig',
];
const isPiece = (name) => name.includes('-');
const ROWS = { 'canal-swamped': 211 };

const FLOTSAM = DRIFTING.map((name, i) => ({
  frames: isPiece(name) ? dressed(name) : [`drift-${name}`],
  period: 20,
  from: 1200,
  to: 60,
  speed: 0.18 + (i % 3) * 0.05,
  start: -610 * i - 260,
  fade: 40,
  sink: isPiece(name) ? 2 : 1,
  bob: 1,
  bobPeriod: 70 + i * 9,
  parallax: 1.06,
  row: ROWS[name] ?? 204,
}));

export const CANAL_LIFE = [DUCKS, SNAKE];
export const CANAL_AFLOAT = [...FLOTSAM, CASTAWAY];

export const FLOATING = [
  ...['canal-duck', 'canal-ducklings', 'canal-castaway'].flatMap((name) => dressed(name)),
  ...dressed('canal-snake', 3),
  ...DRIFTING.filter(isPiece).flatMap((name) => dressed(name)),
];
