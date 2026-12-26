import { numbered } from './beng-mealea-frames.js';
import { lampLights } from './beng-mealea-lamps.js';
import { lights } from './beng-mealea-light.js';

const row = (rise) => 184 - rise;
const loops = (plane, list) => ({ kind: 'loops', plane, loops: list });

// the stones round each lamp as it lights them, a picture for each (bm_new_court_light.py), and how far they
// reach from its flame
const REACH = { gate: 62, candles: 24 };
const COURT_REACH = 38;

// it draws in and out with the flame, and never on a beat the eye could count
const FLICKERS = [0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1];

export const litStones = ([x, rise], name, look = {}) => ({
  frames: FLICKERS.map((beat) => `heap-lit-${name}-${beat}`),
  ...{ x, y: row(rise) - (REACH[name] ?? COURT_REACH), period: 7, blend: 'source-over' },
  ...look,
});

// under the thorns, which grow before those stones
export const litCourt = (flames) =>
  loops(
    'road',
    flames.map((flame, lamp) => litStones(flame, lamp, { lamp, phase: lamp * 19 })),
  );

// moths about a flame, each on a side of it: [lamp, across, up]
const MOTHS = [
  [0, -7, 11],
  [2, 7, 9],
  [3, -6, 12],
];

export const moths = (flames) =>
  loops(
    'front',
    MOTHS.map(([lamp, across, up], index) => ({
      frames: numbered('heap-moth', 4),
      ...{ x: flames[lamp][0] + across, y: row(flames[lamp][1]) - up },
      ...{ period: 4 + (index % 3), phase: index * 5, lamp },
    })),
  );

// the raiders' lamps with their flames as they are painted: laid on as light, they would be white on the
// stones they light
export const burning = (flames, place) => {
  const [fire, halo] = lampLights(flames, place);

  return [
    loops(
      'behind',
      fire.loops.map((loop) => ({ ...loop, blend: 'source-over' })),
    ),
    { ...halo, lights: halo.lights.map((light) => ({ ...light, alpha: 0.12 })) },
  ];
};

// two bowls, one on either side, in which the coals glow on when the flames are out: a warm note stays there
// all through the fight
const COALS_LAST = [1, 4];
const COALS = numbered('heap-ember', 4);

export const embers = (flames) => {
  const bowls = COALS_LAST.map((lamp) => flames[lamp]);

  return [
    loops(
      'behind',
      bowls.map(([x, rise], index) => ({
        ...{ frames: COALS, x, foot: row(rise) + 2, period: 14, phase: index * 23 },
      })),
    ),
    lights(
      'behind',
      bowls.map(([x, rise], index) => ({
        ...{ name: 'heap-ember-halo', x, y: row(rise) - 14, alpha: 0.9 },
        ...{ pulse: 210 + index * 70, depth: 0.35 },
      })),
    ),
  ];
};
