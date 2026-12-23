import { numbered } from './beng-mealea-frames.js';
import { lights } from './beng-mealea-light.js';

const loops = (list) => ({ kind: 'loops', plane: 'road', loops: list });

// the row the rain stands on in the last gallery, and where the three blades of the evening go into it
const WATER = 188;
const BAY = { x: 1044, y: 138 };

// her light goes by along the far wall, there and mirrored in the water: it comes out of the dark at one
// end of the arcade and is gone again at the other
const HERS = { from: 992, to: 1106, speed: 0.24, every: 760, start: -330 };
const past = (y, look) => ({ ...HERS, ...look, y });

const drop = (x, phase) => ({
  frames: [...numbered('ring-flood', 6), ...Array(16).fill('ring-flood-5')],
  x,
  y: WATER - 4,
  period: 6,
  phase,
  blend: 'source-over',
  alpha: 0.8,
});

// what crumbles off the ridge that gives way, and the ring it leaves in the water
const crumbs = (x, phase) => [
  {
    frames: numbered('dress/roofs-crumbs', 4),
    x,
    y: WATER - 28,
    period: 6,
    phase,
    blend: 'source-over',
  },
  drop(x, phase * 5),
];

// the drowned gallery under the ridge, from the back to the front: she goes by behind the nearer pillars
export const LAST_GALLERY = [
  lights('road', [
    { name: 'roofs-blades', ...BAY, alpha: 0.9, pulse: 340, depth: 0.5 },
    // the evening through the porch, on the stones he stands on
    { name: 'roofs-sill-light', x: 1070, y: 143, alpha: 1, pulse: 380, depth: 0.2 },
  ]),
  {
    kind: 'seaTrails',
    color: 'bird',
    plane: 'road',
    trails: [
      past(155, { sprite: 'her-halo-small', alpha: 0.8 }),
      past(172, { frames: numbered('her-far', 4), period: 11 }),
      past(WATER + 2, { frames: numbered('her-far', 4), period: 11, alpha: 0.4 }),
    ],
  },
  loops([
    { frames: ['dress/roofs-last-posts'], ...BAY },
    {
      frames: numbered('dress/roofs-glints', 4),
      x: 1035,
      y: WATER,
      period: 13,
      blend: 'source-over',
      alpha: 0.85,
    },
    ...crumbs(1026, 0),
    ...crumbs(1063, 11),
    drop(988, 60),
  ]),
];

export const LAST_GALLERY_FX = [
  'roofs-blades',
  'roofs-sill-light',
  'dress/roofs-last-posts',
  'her-halo-small',
  ...numbered('her-far', 4),
  ...numbered('dress/roofs-glints', 4),
  ...numbered('dress/roofs-crumbs', 4),
];
