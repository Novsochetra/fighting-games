// what the world does at each phase of the sun, one row for a phase; between two rows everything slides. To change a
// zone's light, change the row that lies in its bite.
// tone: what the shade leaves of the sky's colour and of the ground's (names in the theme's `eclipse.tones`)
// hole, reach: how clear the air stays round the sun, and how far; glare: its light on what stands near it
// lamps: how strong the lamps look; people: the light kept round whoever fights
// rim: the bronze edge toward the sun; flecks: the spots of light under leaves
const ROWS = [
  // at, tone, hole, reach, glare, lamps, people, rim, flecks
  [0, 'morning', 0, 90, 0.05, 0.45, 0, 0, 0.72],
  [0.22, 'thinner', 0.2, 96, 0.06, 0.5, 0, 0, 0.72],
  [0.38, 'silver', 0.4, 100, 0.08, 0.6, 0, 0, 0.72],
  [0.5, 'pewter', 0.5, 100, 0.1, 0.7, 0.06, 0, 0.8],
  [0.64, 'steel', 0.55, 92, 0.09, 0.85, 0.14, 0, 0.72],
  [0.8, 'dusk', 0.55, 80, 0.09, 1, 0.24, 0.5, 0.65],
  [0.9, 'hush', 0.55, 68, 0.08, 1, 0.26, 0.9, 0.6],
  [1, 'totality', 0.8, 62, 0.04, 1, 0.24, 1, 0],
  // the first bead of light, and the day it brings back
  [1.04, 'ring', 0.9, 90, 0.12, 1, 0.16, 1, 0],
  [1.2, 'thinner', 0.9, 118, 0.18, 0.8, 0, 0.8, 0.6],
  [2, 'day', 0, 118, 0.06, 0.45, 0, 0, 0.72],
];

export const LIGHT = ROWS.map(([at, tone, hole, reach, glare, lamps, people, rim, flecks]) => ({
  at,
  tone,
  hole,
  reach,
  glare,
  lamps,
  people,
  rim,
  flecks,
}));
