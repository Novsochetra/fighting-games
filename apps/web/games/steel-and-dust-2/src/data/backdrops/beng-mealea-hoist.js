import { numbered, ordered } from './beng-mealea-frames.js';

// the lamp aboard flickers all the way up, and is out again at the top
const FLICKERS = 45;
const LAMP_BURNING = Array.from({ length: FLICKERS }, (_, i) => ({
  at: (i + 1) / FLICKERS,
  name: `ride/hoist-lit-${(i + 1) % 3}`,
}));

// on its last stretch its new timber goes to slate step by step, till it is as it stands in the court
// (bm_scene_sanctuary_evening.py)
const EVENING = { from: 0.8, step: 0.0257 };
const INTO_THE_EVENING = numbered('ride/hoist-eve', 8).map((name, i) => ({
  at: EVENING.from + i * EVENING.step,
  name,
}));

// and there its block goes on swinging, slower at either end (bm_scene_sanctuary_sling.py)
const SWINGS = ordered('ride/hoist-swing', '0012344321');

// the bamboo masts the deck runs between keep with it across the screen, from the hall's sill to the baulks
// under the court they are lashed to (bm_scene_hoist_rim.py)
const GUIDES = [-4, 106].map((x) => ({ name: 'ride/hoist-masts', x, drifts: 1 }));

// the box of stones comes down at twice its speed on a rope of its own, and is past half way up
const WEIGHT = [
  { name: 'ride/hoist-rope', x: 153, drifts: 1, repeat: true },
  { name: 'ride/counterweight', x: 130, drifts: 1, from: 720, parallax: 2 },
];

// the shaft goes across the screen with the deck, so the deck goes straight up it: it is as much
// wider than the screen (bm_scene_hoist.py), and the box runs between its far wall and the heap on
// both its sides, behind the ends of the raiders' planks
const CROSSES = 236;
const OPEN = 176;
const TALL = 684;
const inShaft = ({ name, column, foot, ...look }) => ({
  name,
  x: column - CROSSES,
  from: TALL - foot,
  drifts: 1,
  ...look,
});

// the rain that finds its way in under the court falls past them to the hall (bm_scene_pass_fall.py)
const falling = (name) => {
  const frames = numbered(name, 12);

  return { name: frames[0], frames, period: 3, x: 216 - CROSSES, drifts: 1 };
};
const RAIN = { ...falling('ride/hoist-water'), repeat: true };

// where it falls before the cornice, on both sides of the line
const OVER_THE_CORNICE = { ...falling('ride/hoist-water-lip'), from: -20, join: true };

// and what it throws up where a stone of the far wall stands in its way (bm_scene_hoist_wall.py)
const SPLASH = numbered('ride/hoist-splash', 12);
const ON_THE_STONES = [310, 426].map((foot) =>
  inShaft({ name: SPLASH[0], frames: SPLASH, period: 3, column: 211, foot }),
);

// the raiders' lamps on the way: [picture, its left column, the row under it, its flame in it]
const LAMPS = [
  ['pass-lamp-short', 122, 468, [2, 15]],
  ['pass-lamp-floor', 452, 479, [3, 5]],
  ['pass-lamp-hang', 160, 616, [2, 28]],
  ['pass-lamp-shelf', 520, 341, [4, 7]],
].map(([lamp, column, foot, flame], i) => {
  const frames = numbered(`dress/${lamp}`, 4);

  return inShaft({ name: frames[0], frames, period: 6 + (i % 2), column, foot, lights: [flame] });
});

// the wet that finds its way down the far wall, and the roots the air of the shaft moves
const RUNS = numbered('fx/trickle-cool', 4);
const HANGING = numbered('ride/hoist-hang', 4);
const ON_THE_WALL = [
  [266, 214],
  [318, 402],
  [286, 548],
  [370, 382],
].map(([column, foot], i) =>
  inShaft({ name: RUNS[0], frames: RUNS, period: 7 + (i % 3), column, foot }),
);
const hanging = (column, foot, period) =>
  inShaft({ name: HANGING[0], frames: HANGING, period, column, foot });
const IN_THE_AIR = [hanging(358, 182, 34), hanging(194, 198, 41)];

// under the rim the evening falls through a cleft onto a ledge with a basin in it, and the fireflies have
// found that before he does (bm_scene_hoist_moon.py, bm_scene_hoist_glow.py)
const GLOW = numbered('ride/hoist-glow', 8);
const ON_THE_LEDGE = [
  inShaft({ name: RUNS[0], frames: RUNS, period: 8, column: 541, foot: 202 }),
  inShaft({ name: GLOW[0], frames: GLOW, period: 15, column: 478, foot: 170 }),
];

const FAR_IN = [[188, 495]];

const SITS = ordered('dress/dove', '000010100000100');
const DOVE = inShaft({ name: SITS[0], frames: SITS, period: 14, column: 72, foot: 669 });

// under the sill of the hole the raiders broke in from, the last of the shaft (bm_scene_hoist_throat.py),
// and the flame of the lamp on it, that the court lights again once he has stepped off. It has no halo: laid
// over the night's blue that is green, and the court has none
const THROAT = { column: 244, foot: 120 };
const FLAME = numbered('fx/flame-lamp', 8);
const UNDER_THE_COURT = [
  { ...inShaft({ name: 'ride/hoist-throat', ...THROAT }), join: true },
  { ...inShaft({ name: FLAME[0], frames: FLAME, period: 5, column: 299, foot: -11 }), join: true },
];

// one pale light comes out from behind the rocks near the rim as he comes up to it, and goes across the
// mouth behind all that hangs in it; what it goes by takes a little of it (bm_scene_hoist_her.py). Its
// pictures are square, with it in their middle
const HER = numbered('ride/hoist-her', 4);
const aloft = (size) => ({
  blend: 'lighter',
  x: 483 - CROSSES - size / 2,
  drifts: 1,
  from: 452 - size / 2,
  flies: { at: 37 - size / 2, dx: -1.2, dy: -0.65 },
});
const PALE_LIGHT = { name: HER[0], frames: HER, period: 9, ...aloft(104) };
const NEAR_HER = { name: 'ride/hoist-her-near', front: true, ...aloft(76) };

const SHAFT = [
  { name: 'ride/hoist-back', x: OPEN - CROSSES, drifts: 1, lights: FAR_IN },
  ...ON_THE_WALL,
  RAIN,
  ...ON_THE_STONES,
  PALE_LIGHT,
  ...WEIGHT,
  ...GUIDES,
  { name: 'ride/hoist-shaft', x: -CROSSES, drifts: 1 },
  ...IN_THE_AIR,
  DOVE,
  ...LAMPS,
  // over the line the hall's picture ends on, the rain over it, and over the one the court's ground does
  { name: 'ride/hoist-join', x: -CROSSES, from: -20, drifts: 1, join: true },
  OVER_THE_CORNICE,
  ...UNDER_THE_COURT,
  // the stones the court's ground ends on go on under that line (bm_scene_hoist_seam.py)
  { ...inShaft({ name: 'ride/hoist-seam', column: 318, foot: 38 }), join: true },
  { name: 'ride/hoist-rim', x: -CROSSES, from: 558, drifts: 1, join: true },
  ...ON_THE_LEDGE,
  NEAR_HER,
];

// three screens up through the heap, out of the lamps' light and into the blue hour
export const BM_HOIST = {
  carrier: {
    name: 'ride/hoist',
    lit: 'ride/hoist-lit-0',
    rested: 'ride/hoist-dusk',
    swings: { names: SWINGS, period: 13 },
    top: 90,
    ropes: [50],
    rope: 'ride/hoist-rope',
    knot: 6,
    ropeTop: 68,
    frames: [...LAMP_BURNING, ...INTO_THE_EVENING],
    sway: { amount: 1, period: 150 },
  },
  cue: 'light',
  // the shaft's mouth in the court, there too once the hoist is at rest (its dress), its lamp lit
  opening: { shaft: 'dress/heap-hoist-mouth-lit' },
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
    seams: 'under',
    layers: SHAFT,
  },
};
