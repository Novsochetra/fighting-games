import { numbered } from './beng-mealea-frames.js';
import { lampLights } from './beng-mealea-lamps.js';
import { lights } from './beng-mealea-light.js';

const row = (rise) => 184 - rise;
// what stands round a lamp as that lights it, and nothing else: each has a picture of its own stones, amber,
// then only warm, then their own teal (bm_scene_sanctuary_relit.py)
// The gate's reaches farther
const HALF = { court: 38, gate: 62 };

// it draws in and out with the flame, and never on a beat the eye could count
const FLICKERS = [0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 0, 1];
export const litFrames = (picture) => FLICKERS.map((beat) => `heap-lit-${picture}-${beat}`);

const lit = ([x, rise], index, lamp, picture = lamp) => ({
  frames: litFrames(picture),
  ...{ x, y: row(rise) - (HALF[lamp] ?? HALF.court), period: 7, phase: index * 19, lamp },
});

export const litStones = (flames, place = (index) => index) => ({
  kind: 'loops',
  plane: 'behind',
  loops: flames.map((flame, index) => lit(flame, index, place(index))),
});

// the first of them shines on the hoist too, once that stands there: on its way up it is somewhere else
export const litHoist = (flames) => ({
  kind: 'loops',
  plane: 'behind',
  ride: false,
  loops: [lit(flames[0], 0, 0, 'hoist')],
});

// moths about a flame, each on a side of it: [lamp, across, up]
const MOTHS = [
  [0, -7, 11],
  [2, 7, 9],
  [3, -6, 12],
];

export const moths = (flames) => ({
  kind: 'loops',
  plane: 'front',
  loops: MOTHS.map(([lamp, across, up], index) => ({
    frames: numbered('heap-moth', 4),
    ...{ x: flames[lamp][0] + across, y: row(flames[lamp][1]) - up },
    ...{ period: 4 + (index % 3), phase: index * 5, lamp },
  })),
});

// the raiders' lamps with their flames as they are painted: laid on as light, they would be white on the
// stones they light
export const burning = (flames, place) => {
  const [fire, halo] = lampLights(flames, place);

  return [
    {
      ...fire,
      plane: 'behind',
      loops: fire.loops.map((loop) => ({ ...loop, blend: 'source-over' })),
    },
    { ...halo, lights: halo.lights.map((light) => ({ ...light, alpha: 0.12 })) },
  ];
};

// two bowls, one on either side, in which the coals glow on when the flames are out: a warm note stays there
// all through the fight
export const COALS_LAST = [1, 4];
const COALS = numbered('heap-ember', 4);
const COALS_HALF = 14;

export const embers = (flames) => [
  {
    kind: 'loops',
    plane: 'behind',
    loops: COALS_LAST.flatMap((lamp, index) => {
      const [x, rise] = flames[lamp];

      return [
        { frames: [`heap-lit-ember-${lamp}`], x, y: row(rise) - COALS_HALF },
        { frames: COALS, x, foot: row(rise) + 2, period: 14, phase: index * 23 },
      ];
    }),
  },
  lights(
    'behind',
    COALS_LAST.map((lamp, index) => ({
      name: 'heap-ember-halo',
      x: flames[lamp][0],
      y: row(flames[lamp][1]) - 14,
      alpha: 0.9,
      pulse: 210 + index * 70,
      depth: 0.35,
    })),
  ),
];
