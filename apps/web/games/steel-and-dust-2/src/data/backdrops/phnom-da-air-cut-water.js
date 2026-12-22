export const four = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

const FOAM = { 8: 20, 12: 30, 16: 30, 24: 52 };
const streamOf = (width) => (width > 16 ? `fall-mid-${width}-0` : `runoff-mid-${width}-0`);

// water off an edge at `y`, down to the flood wherever it has risen to, or to a floor (`to`)
const pour = (width, x, y, to) => ({
  frames: [streamOf(width)],
  x,
  y,
  phase: x * 3,
  alpha: width > 12 ? 1 : 0.8,
  fall: {
    speed: 2.4,
    ...(to && { to }),
    lip: { frames: [`lip-${width}`], sink: 3 },
    foam: { frames: four(`froth-${FOAM[width]}`), period: 6, sink: 1 },
  },
});

// a tread of the cart ramp, whose lower end is at `edge`, with the rain running down it
const treadOf = (edge, row) => ({
  frames: four('stair'),
  x: edge - 4,
  y: row - 5,
  period: 5,
  flip: true,
  alpha: 0.7,
});

// the spur's run-off comes down a cane out of the yard's wall, runs along its top and goes over its
// end in three strands; the yard's wall has a drain of its own that pours into the trench, and a notch
// behind the cover's near end
const POURS = [
  pour(8, 57, 139),
  pour(8, 200, 121),
  pour(12, 372, 137),
  pour(8, 616, 106, 129),
  pour(8, 617, 160),
  pour(12, 746, 153),
  pour(8, 962, 123, 168),
  pour(8, 1034, 131, 153),
  pour(12, 1122, 61, 153),
];

// what feeds the first two, along the ledge behind each lip; and what the trough spills down its shelf
const RILLS = [
  { frames: four('dress/cut-rill'), x: 48, y: 134, period: 5 },
  { frames: four('dress/cut-rill'), x: 191, y: 118, period: 6 },
  { frames: four('dress/cut-dribble'), x: 221, y: 73, period: 6 },
];

const SPUR_END = [
  { frames: four('dress/cut-rivulet'), x: 718, y: 69, period: 4 },
  { frames: four('dress/cut-strands'), x: 730, foot: 155, period: 5 },
];

// before the cover's boards, which hide what the road's own plane has: the end wall's stream runs on
// along them to the one that is gone and falls into the shaft, where it foams on what stands there
// till that has come up to the boards; then the flood itself turns before the gap and goes down
const GAP = 1100;
export const CUT_COVER_WATER = [
  { frames: ['dress/cut-seep'], x: GAP, y: 153, phase: 5, fall: { speed: 2.4 } },
  { frames: four('dress/cut-cover-run'), x: GAP + 9, y: 151, period: 4 },
  { frames: four('froth-20'), x: GAP, y: -6, period: 6, onWater: true, shows: [162, 168] },
  {
    frames: four('dress/cut-whirl'),
    x: GAP,
    y: 1,
    width: 54,
    height: 10,
    period: 5,
    alpha: 0.8,
    onWater: true,
    shows: [164, 159],
  },
];

// the ramp's treads first: what falls onto them lies over their film
const RAMP = [treadOf(624, 128), treadOf(640, 136), treadOf(672, 144)];

export const CUT_WATER = [...RAMP, ...POURS, ...RILLS, ...SPUR_END];

// what a ring on the flood waits on between two drops
const NO_RING = 'dress/cut-ring-none';

export const CUT_WATER_FX = [
  ...['rivulet', 'rill', 'dribble', 'strands', 'cover-run'].flatMap((name) =>
    four(`dress/cut-${name}`),
  ),
  ...four('cut-reflect'),
  'dress/cut-seep',
  NO_RING,
];

const reflected = (look) => ({
  period: 9,
  phase: look.x,
  blend: 'lighter',
  onWater: true,
  y: 0,
  ...look,
});

export const CUT_REFLECTIONS = [
  reflected({ frames: four('cut-reflect'), x: 106, alpha: 1 }),
  reflected({ frames: four('reflect-torch'), x: 418, alpha: 0.4 }),
  reflected({ frames: four('reflect-torch'), x: 846, alpha: 0.45 }),
];

// what drips off the edge of every roof: `[x, row, fall]`, the first of them down to the flood
const TO_THE_FLOOD = [
  [238, 150, 28],
  [524, 156, 20],
  [104, 137, 36],
  [146, 137, 34],
  [306, 140, 38],
  [330, 141, 36],
  [822, 157, 19],
  [883, 157, 19],
];
const TO_THE_GROUND = [
  [852, 151, 15],
  [676, 102, 50],
  [404, 119, 12],
  [823, 86, 34],
  [874, 86, 34],
  [756, 68, 52],
  [1079, 101, 50],
];

export const CUT_DRIPS = [...TO_THE_FLOOD, ...TO_THE_GROUND].map(([x, y, fall]) => ({
  x,
  y,
  fall,
}));

// a drop falls every 80 ticks, each edge's 29 behind the one before it, and lands half way through
const RING_BEAT = 5;
const landing = (index) => index * 29 + 40;

export const CUT_DRIP_RINGS = TO_THE_FLOOD.map(([x], index) => ({
  frames: [0, 1, 2, 2].map((frame) => `rain-ring-${frame}`).concat(Array(12).fill(NO_RING)),
  x,
  y: 1,
  period: RING_BEAT,
  phase: landing(index),
  onWater: true,
}));
