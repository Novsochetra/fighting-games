import { PASSAGES_LAMPS } from '../missions/specs/24-beng-mealea-lamps.js';
import { numbered } from './beng-mealea-frames.js';
import { lampLights } from './beng-mealea-lamps.js';
import { lights, shaft } from './beng-mealea-light.js';
import { flames, shrinking } from './beng-mealea-passages-flames.js';

const ROAD = 184;
const row = (rise) => ROAD - rise;
const loops = (list) => ({ kind: 'loops', plane: 'road', loops: list });

// the light of each lamp is painted on the wall. While hers is near and burns it low, the dark comes back over
// that (bm_new_passages_gloom.py): its pictures are square, with the flame in their middle
const GLOOM = 112;
const [LEAST, MORE, MOST] = numbered('pass-gloom', 3);
const gloomOf = ([x, rise], lamp) => ({
  ...{ frames: [], x, y: row(rise) - GLOOM / 2, blend: 'multiply', lamp },
  dim: shrinking([MOST], [MOST], [MORE], [LEAST]),
});

const [, HALOS] = lampLights(PASSAGES_LAMPS.flames);

// before the goddess in her niche two bowls burn that nobody guards: [across, the flame's rise]
const OFFERED = [
  [736, 48],
  [770, 48],
];

export const PASSAGES_LIGHT = [
  loops(PASSAGES_LAMPS.flames.map(gloomOf)),
  flames(PASSAGES_LAMPS.flames),
  { ...HALOS, lights: HALOS.lights.map((halo) => ({ ...halo, alpha: 0.24 })) },
  loops(
    OFFERED.map(([x, rise], i) => ({
      frames: numbered('flame-lamp', 8),
      ...{ x, foot: row(rise) + 2, period: 5, phase: i * 13, blend: 'lighter' },
    })),
  ),
  // the evening, down through the broken roofs: onto the stones he lands on, through both floors of the hall, and
  // all the way down the shaft of the hoist
  lights('road', [
    ...shaft('pass', { x: 44, rise: 32, alpha: 0.24 }),
    ...shaft('pass', { x: 484, rise: 0, alpha: 0.4, pulse: 480, pool: 0.4 }),
    ...shaft('pass', { x: 1056, alpha: 0.3, pulse: 560 }),
  ]),
];
