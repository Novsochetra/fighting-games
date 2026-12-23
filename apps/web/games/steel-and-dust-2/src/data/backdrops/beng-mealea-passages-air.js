import { lastOf } from '../../lib/lists.js';
import { PASSAGES_LAMPS } from '../missions/specs/24-beng-mealea-lamps.js';
import { numbered } from './beng-mealea-frames.js';
import { lampLights } from './beng-mealea-lamps.js';
import { lights, shaft } from './beng-mealea-light.js';
import { PASSAGES_LIGHT } from './beng-mealea-passages-light.js';
import { PASSAGES_WATER } from './beng-mealea-passages-water.js';

const MOTES = numbered('motes-pale', 4);
const inShaft = ([x, y, phase]) => ({
  frames: MOTES,
  blend: 'lighter',
  x,
  y,
  period: 26,
  phase,
  alpha: 0.8,
});

// the flames themselves are the zone's own (beng-mealea-passages-flames.js)
const [, WIDE_HALOS] = lampLights(PASSAGES_LAMPS.flames);
// one lamp on a screen is the light he goes to; the halo of one beside it would hide its own bowl
const BIG = [1, 3, 5];
const HALOS = {
  ...WIDE_HALOS,
  lights: WIDE_HALOS.lights.map((halo, i) => (BIG.includes(i) ? halo : { ...halo, alpha: 0.32 })),
};

const DUST = numbered('dust-small-cool', 7);

// three that stay when the others have burst out of the vault: over the hall, and in the hoist's shaft
const BAT = numbered('pass-bat', 6);
const FAR_BAT = numbered('pass-bat-far', 6);
const across = (y, [from, to], { frames = BAT, speed, every, start }) => ({
  frames,
  period: 4,
  blend: 'source-over',
  y,
  from,
  to,
  speed,
  every,
  start,
});
const STRAGGLERS = {
  kind: 'seaTrails',
  plane: 'road',
  trails: [
    across(58, [330, 566], { speed: 1.1, every: 520, start: -120 }),
    across(74, [560, 250], { frames: FAR_BAT, speed: 1.4, every: 710, start: -400 }),
    across(46, [1180, 960], { speed: 1.2, every: 470, start: -90 }),
  ],
};

export const PASSAGES_AIR = [
  ...PASSAGES_LIGHT,
  HALOS,
  ...PASSAGES_WATER,
  lights('road', [
    ...shaft('pass', { x: 44, rise: 32, alpha: 0.26 }),
    ...shaft('pass', { x: 300, rise: -8, alpha: 0.42, pulse: 540 }),
    // down through both the broken floors of the hall to its cellar, where a crate stands in it: its pool
    // is a weak one, or the step under that is lost
    ...shaft('pass', { x: 497, rise: -8, alpha: 0.44, pulse: 480, pool: 0.4 }),
    ...shaft('pass', { x: 900, rise: 40, alpha: 0.2, pulse: 620 }),
    ...shaft('pass', { x: 1066, alpha: 0.34, pulse: 560 }),
  ]),
  {
    kind: 'loops',
    plane: 'front',
    loops: [
      [30, 46, 0],
      [254, 70, 31],
      [448, 34, 57],
      [488, 112, 19],
      [856, 44, 12],
      [1050, 50, 70],
    ].map(inShaft),
  },
  STRAGGLERS,
  // dust off the roof the raiders have propped, and what of it hangs in the air
  {
    kind: 'loops',
    plane: 'front',
    loops: [
      [622, 128, 0],
      [672, 134, 61],
      [596, 182, 97],
    ].map(([x, foot, phase]) => ({
      frames: [...DUST, ...Array(12).fill(lastOf(DUST))],
      blend: 'source-over',
      x,
      foot,
      period: 7,
      phase,
      alpha: 0.8,
    })),
  },
  {
    kind: 'trickle',
    plane: 'front',
    emitters: [
      ...[604, 628, 644, 676, 694].map((x) => ({ x, y: 134 })),
      // from where the roof still hangs on the vault
      { x: 566, y: 50 },
    ],
  },
];
