import { PASSAGES_LAMPS } from '../missions/specs/24-beng-mealea-lamps.js';
import { numbered } from './beng-mealea-frames.js';
import { lights } from './beng-mealea-light.js';
import { flames, shrinking } from './beng-mealea-passages-flames.js';
import { HUNG_ROOTS } from './beng-mealea-passages-hung.js';

const ROAD = 184;
const WALL = { from: -150, width: 1400 };
// its pictures go on so far over the screen's top, for when the ground shakes
const OVERSCAN = 8;

const row = (rise) => ROAD - rise;
const loops = (list) => ({ kind: 'loops', plane: 'road', loops: list });
const warm = { blend: 'hard-light', period: 11 };

// the rounds are laid by their middle, two rows over the flame's own
const OVER_FLAME = 70;

// the lamps nobody guards: [across, the flame's rise], on a pier of the one cellar and the other's floor
const SMALL = [
  [566, 18],
  [755, 1],
];

// the lamp by the squeeze, that her light puts low
const BESIDE = 3;

const SHRINE = { x: 756, rise: 70 };
const CANDLES = [
  [733, 65],
  [781, 65],
];

// the gloom of the whole zone and the day that falls into it (bm_scene_pass_light.py), laid over the
// wall, the stones and the dressing at once and under all who fight: `hard-light` sinks a stone into
// blue where it is dark and lifts it where it is light. Then what each lamp turns warm behind it and
// under it, which goes blue again while her light is near, and the round of the niche's candles
const SHADE_AND_ROUNDS = loops([
  { frames: ['pass-shade'], x: WALL.from + WALL.width / 2, y: -OVERSCAN, blend: 'hard-light' },
  ...PASSAGES_LAMPS.flames.map(([x, rise], lamp) => ({
    ...warm,
    period: 19,
    // not through the wall's openings, so each lamp has a round of its own
    frames: numbered(`pass-lamp-${lamp}`, 2),
    x,
    y: row(rise) - OVER_FLAME,
    phase: lamp * 7,
    lamp,
    dim: shrinking([], ...['bowl', 'small', 'mid'].map((size) => [`pass-lamp-${lamp}-${size}`])),
  })),
  ...SMALL.map(([x, rise], i) => ({
    ...warm,
    period: 23,
    frames: numbered(`pass-lamp-low-${i}`, 2),
    x,
    y: row(rise) - OVER_FLAME,
    phase: i * 9,
  })),
  // and along the underside of the roof that slid (bm_scene_pass_underside.py)
  {
    ...warm,
    frames: ['pass-lamp-under'],
    x: 640,
    y: 34,
    lamp: BESIDE,
    dim: shrinking([], [], ['pass-lamp-under-low'], ['pass-lamp-under-low']),
  },
  {
    ...warm,
    frames: [0, 1, 2, 1].map((turn) => `pass-shrine-${turn}`),
    x: SHRINE.x,
    y: row(SHRINE.rise) - OVER_FLAME + 2,
  },
  ...HUNG_ROOTS,
]);

const UNGUARDED = loops(
  SMALL.map(([x, rise], i) => ({
    frames: numbered('flame-lamp', 8),
    x,
    foot: row(rise) + 2,
    period: 5,
    phase: i * 13,
    blend: 'lighter',
  })),
);

const OFFERED = [
  loops(
    CANDLES.map(([x, rise], i) => ({
      frames: numbered('flame-candle', 6),
      x,
      foot: row(rise),
      period: 6,
      phase: i * 11,
    })),
  ),
  lights(
    'road',
    CANDLES.map(([x, rise], i) => ({
      name: 'halo-candle',
      x,
      y: row(rise) - 16,
      alpha: 0.7 - i * 0.1,
      flicker: 0.2,
    })),
  ),
];

export const PASSAGES_LIGHT = [
  SHADE_AND_ROUNDS,
  flames(PASSAGES_LAMPS.flames),
  UNGUARDED,
  ...OFFERED,
];
