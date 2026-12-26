import { numbered, ordered } from './beng-mealea-frames.js';

// the shaft goes across the screen with the deck, so the deck goes straight up it: its one picture is as much
// wider than the screen (bm_new_passages_lift.py)
const CROSSES = 236;
const TALL = 684;
const inShaft = ({ column, foot, ...look }) => ({
  x: column - CROSSES,
  from: TALL - foot,
  drifts: 1,
  ...look,
});

// the box of stones comes down behind the deck at twice its speed, on a rope of its own, and is past half way up
const WEIGHT = [
  { name: 'ride/hoist-rope', x: 314 - CROSSES, drifts: 1, repeat: true },
  { name: 'ride/counterweight', x: 293 - CROSSES, drifts: 1, from: 720, parallax: 2 },
];

// the flames of the raiders' lamps on the way, which are painted with it: [column, the row under the flame]
const FLAME = numbered('fx/flame-lamp', 8);
const FLAMES = [
  [178, 632],
  [417, 344],
  [426, 139],
].map(([column, foot], i) =>
  inShaft({ name: FLAME[0], frames: FLAME, period: 5 + i, column, foot, blend: 'lighter' }),
);

const SITS = ordered('dress/dove', '000010100000100');
const DOVE = inShaft({ name: SITS[0], frames: SITS, period: 14, column: 392, foot: 643 });

// she waits over him in the shaft, and goes up ahead of him as he comes near: [her pictures, the column and the row
// of her heart in them, how high they are, ticks each]
const WAITS = { column: 266, over: 472, at: 78 };
const waiting = ([name, across, down, tall, period]) => ({
  ...{ name: `${name}-0`, frames: numbered(name, 4), period, blend: 'lighter' },
  ...{ x: WAITS.column - CROSSES - across, drifts: 1, from: WAITS.over + down - tall },
  flies: { at: WAITS.at - down, dx: 0.12, dy: -1.7 },
});
const HER = [
  ['ride/hoist-her', 52, 52, 104, 9],
  ['fx/her-wait', 11, 8, 38, 7],
].map(waiting);

const SHAFT = [
  { name: 'ride/hoist-way', x: -CROSSES, drifts: 1 },
  ...WEIGHT,
  ...FLAMES,
  DOVE,
  ...HER,
];

// three storeys up through the fallen temple, out of the lamps' light and into the blue hour
export const BM_HOIST = {
  carrier: {
    name: 'ride/hoist',
    // the row of its picture the heroes stand on, and the one its rope is tied to
    top: 84,
    ropes: [51],
    rope: 'ride/hoist-rope',
    knot: 2,
    ropeTop: 68,
    sway: { amount: 1, period: 150 },
  },
  cue: 'light',
  lotus: false,
  panned: true,
  carryFronts: 'clear',
  daylight: 'dusk',
  ambient: [
    { kind: 'trickle', plane: 'front', emitters: [{ x: 90, y: 0 }], drops: true, during: [0, 0.6] },
    {
      kind: 'fireflies',
      plane: 'front',
      count: 10,
      drift: 0.3,
      top: 20,
      bottom: 180,
      during: [0.65, 1.01],
    },
  ],
  shaft: {
    height: TALL,
    seams: false,
    layers: SHAFT,
  },
};
