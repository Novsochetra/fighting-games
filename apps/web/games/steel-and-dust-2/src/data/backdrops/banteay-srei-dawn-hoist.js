// the hoist up the temple's outer wall; its pictures are set together by concepts/stages/banteay-srei-28/scripts/
// court_hoist.py
import { poses, swallow } from './banteay-srei-dawn-birds.js';

const WALL = 498;
// the row of the Moat's screen the wall's foot stands on
const FOOT = 150;
const SCREEN = 216;
const HEIGHT = WALL - FOOT;

const FLAPS = poses('fx/court-dove', [2, 3]);
// a dove on the wall, by the column of its middle and the row under its feet there; it leaves as the hoist comes near
const dove = (column, foot, { at, dx, dy, period = 5 }) => ({
  name: 'fx/court-dove-0',
  frames: ['fx/court-dove-0', ...FLAPS],
  period,
  x: column - 15,
  from: HEIGHT - foot,
  drifts: 1,
  flies: { at, dx, dy },
});

export const SD_HOIST = {
  carrier: {
    name: 'dress/moat-hoist-floor',
    top: 42,
    ropes: [35],
    rope: 'ride/court-rope',
    knot: 3,
    ropeTop: 21,
    dust: true,
    sway: { amount: 1, period: 170 },
  },
  cue: 'light',
  lotus: false,
  daylight: false,
  openAir: true,
  panned: true,
  skyFade: [0.4, 0.75],
  carryLayers: true,
  carryFronts: { arriving: false },
  // the Courts' ground goes down to the screen's foot, and the wall's own cornice begins there
  kitCourses: (SCREEN - 96) / 16,
  ambient: [
    { kind: 'motes', plane: 'front', count: 12, drift: 0.3, top: 20, bottom: 200 },
    {
      kind: 'bcFlight',
      plane: 'front',
      birds: [swallow([-40, 150], [430, 40], 90), swallow([430, 60], [-60, 120], 420)],
    },
  ],
  shaft: {
    height: HEIGHT,
    seams: false,
    layers: [
      { name: 'ride/court-wall', x: 0, from: -FOOT, drifts: 1 },
      dove(160, 90, { at: 74, dx: 1.1, dy: -1.9 }),
      dove(126, 90, { at: 58, dx: 0.8, dy: -2.2, period: 4 }),
    ],
  },
};
