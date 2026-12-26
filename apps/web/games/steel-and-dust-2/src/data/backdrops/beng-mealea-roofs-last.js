import { numbered } from './beng-mealea-frames.js';

const loops = (list) => ({ kind: 'loops', plane: 'road', loops: list });

// the row the water stands on in the last gallery
const WATER = 204;

// her light goes by along the far wall, there and mirrored in the water: it comes out of the dark at one
// end of the arcade and is gone again at the other
const HERS = { from: 984, to: 1118, speed: 0.24, every: 760, start: -330 };
const past = (y, look) => ({ ...HERS, ...look, y });

// the drowned gallery under the ridge, from the back to the front: she goes by behind its pillar
export const LAST_GALLERY = [
  {
    kind: 'seaTrails',
    color: 'bird',
    plane: 'road',
    trails: [
      past(160, { sprite: 'her-halo-small', alpha: 0.8 }),
      past(177, { frames: numbered('her-far', 4), period: 11 }),
      past(WATER + 4, { frames: numbered('her-far', 4), period: 11, alpha: 0.4 }),
    ],
  },
  loops([{ frames: ['dress/roofs-last-pillar'], x: 1052, y: 149 }]),
];

export const LAST_GALLERY_FX = [
  'dress/roofs-last-pillar',
  'her-halo-small',
  ...numbered('her-far', 4),
];
