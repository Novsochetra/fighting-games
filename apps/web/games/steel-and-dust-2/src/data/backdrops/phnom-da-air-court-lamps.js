const FRAMES = [0, 1, 2, 3];
const HALO = { candle: 26, lamp: 46 };

// the rows of the flood that put the niches' lamps out as it climbs, and let them catch again a while
// after it has fallen from their sills
const BURNING = [186, 190];
const STEAMING = [186, 184, 172, 164];

const flame = ([x, foot], i) => ({
  frames: FRAMES.map((frame) => `flame-candle-${frame}`),
  x,
  foot,
  period: 6,
  phase: i * 5,
});

const halo = ([x, foot, size], alpha) => ({
  name: `halo-${size}`,
  x,
  y: foot - 5 - HALO[size] / 2,
  alpha,
  flicker: 0.16,
});

// [middle, the row its flame stands on, how big its halo is]: the lamps in the
// niches of the causeway's pier and the tower's foot, and the bowl on the plinth beside the tower's door
const NICHES = [
  [203, 185, 'candle'],
  [331, 186, 'candle'],
];
const DOOR = [328, 130, 'lamp'];

// their light on the water, once it has gone down from over them
const underIt = ([x], i) => ({
  frames: FRAMES.map((frame) => `reflect-lamp-${frame}`),
  x,
  y: 1,
  onWater: true,
  shows: [178, 192],
  period: 9,
  phase: i * 7,
  blend: 'lighter',
  alpha: 0.8,
});

const onBricks = ([x]) => ({ name: 'court-niche-pool', x, y: 158, alpha: 0.95, flicker: 0.1 });

const lights = (plane, all) => ({ kind: 'lightSprites', plane, lights: all });

// two threads of steam off each wick as it drowns, and off the wet brick as the water leaves it
const steam = ([x, foot], i) =>
  [-2, 3].map((aside, thread) => ({
    frames: FRAMES.map((frame) => `steam-wisp-${frame}`),
    x: x + aside,
    foot: foot - thread * 4,
    period: 7 + thread,
    phase: i * 11 + thread * 13,
    shows: STEAMING,
  }));

const drowns = (light) => ({ ...light, shows: BURNING });

// someone still keeps the lamps in the causeway's niches: lit from the start, their pools on the
// piers and their light on the water, all of it under the flood while he holds it up
export const COURT_NICHE_LAMPS = [
  lights(
    'road',
    NICHES.map((lamp) => drowns(onBricks(lamp))),
  ),
  { kind: 'loops', plane: 'road', loops: NICHES.map((lamp, i) => drowns(flame(lamp, i))) },
  lights(
    'road',
    NICHES.map((lamp) => drowns(halo(lamp, 0.9))),
  ),
  { kind: 'loops', plane: 'road', loops: NICHES.flatMap(steam) },
  { kind: 'loops', plane: 'front', loops: NICHES.map(underIt) },
  // the candle far inside the tower's door
  lights('front', [{ name: 'court-candle-glow', x: 309, y: 121, alpha: 0.7, flicker: 0.45 }]),
];

// the bowl by the door catches once the guardian is stone again
export const COURT_LAMPS_LIT = [
  { kind: 'loops', plane: 'front', loops: [flame(DOOR, 3)] },
  lights('front', [{ name: 'court-bowl-pool', x: DOOR[0], y: 121, alpha: 1, flicker: 0.12 }]),
  lights('front', [halo(DOOR, 0.6)]),
];

export const COURT_LAMPS_FX = ['court-niche-pool', 'court-bowl-pool', 'court-candle-glow'];
