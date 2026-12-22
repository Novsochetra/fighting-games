import {
  BURN_AIR,
  COURT_AFTER,
  COURT_AIR,
  MOAT_AIR,
  TERRACE_AIR,
  WALL_AIR,
} from './banteay-srei-air.js';
import { BASKET_SMOKE, COURT_BLAZE, COURT_DAYBREAK, ROOF_FIRE } from './banteay-srei-fires.js';
import { COURT_SUNRISE } from './banteay-srei-lights.js';

const far = (name, extra = {}) => ({ name, parallax: 0.12, fade: true, ...extra });

// the plumes lean left, away from the sun; each picture's plumes stand on their fires by row 172
const smoke = (name, parallax = 0.1) => ({
  name,
  parallax,
  order: 0.11,
  fade: true,
  plume: { foot: 172, lean: 7, sway: 2, period: 320 },
});

const mid = (name) => ({ name, parallax: 0.25, fade: true, ride: false });
const near = (name) => ({ name, parallax: 0.45, fade: true, ride: false });

const MOAT_CUT = 1302;
const TERRACE_CUT = 724;

// a gate's three pillars (900 wide, the middle one 202-246) just behind the road, so they never
// hide a fighter, at the road's own pace: the zone's scene stops on the middle one (`cutAt`) and the
// next one's starts there, so the two never lie over each other; drawn over the rest of the scene
const gatePillars = (name, cut) => ({
  name,
  parallax: 1,
  anchor: 'zone',
  shiftX: cut - 224,
  once: true,
  uncut: true,
  order: 2,
  ride: false,
});

export const BANTEAY_SREI_SCENES = {
  moat: {
    plate: { name: 'back-first-light', parallax: 0.03 },
    grade: { multiply: ['firstLight', 0.14], sun: ['sunRim', 0.06] },
    layers: [
      smoke('moat-smoke'),
      far('moat-far'),
      {
        name: 'moat-water',
        parallax: 0.2,
        fade: true,
        ride: false,
        ripple: { top: 170, amount: 1, period: 80 },
      },
      mid('moat-mid'),
      // the mist lies on the water behind the causeway, not over the stones
      { name: 'moat-mist', parallax: 0.3, drift: -0.15, fade: true, ride: false },
      near('moat-near'),
      gatePillars('wall-pillars', MOAT_CUT),
    ],
    fronts: [{ name: 'moat-front', parallax: 1.3 }],
    cutAt: MOAT_CUT,
    ambient: MOAT_AIR,
  },
  wall: {
    plate: { name: 'back-red-dawn', parallax: 0.03 },
    grade: { multiply: ['redDawn', 0.12], sun: ['sunRim', 0.08] },
    layers: [smoke('wall-smoke', 0.14), far('wall-far'), mid('wall-mid'), near('wall-near')],
    fronts: [{ name: 'wall-front', parallax: 1.3 }],
    ambient: WALL_AIR,
  },
  burn: {
    plate: { name: 'back-smoke', parallax: 0.03 },
    grade: { multiply: ['smoke', 0.16], sun: ['blaze', 0.1] },
    layers: [smoke('burn-smoke', 0.18), far('burn-far'), mid('burn-mid'), near('burn-near')],
    fronts: [{ name: 'burn-front', parallax: 1.3 }],
    ambient: [...BURN_AIR, ...ROOF_FIRE],
  },
  terrace: {
    plate: { name: 'back-sunrise', parallax: 0.03 },
    grade: { multiply: ['sunrise', 0.06], sun: ['sunRim', 0.1] },
    layers: [
      far('terrace-far'),
      mid('terrace-mid'),
      near('terrace-near'),
      gatePillars('terrace-pillars', TERRACE_CUT),
    ],
    cutAt: TERRACE_CUT,
    // its far haze stays on its own stretch, never over the galleries' smoke behind the hoist
    cutOwnStart: true,
    fronts: [],
    ambient: TERRACE_AIR,
  },
  court: {
    plate: { name: 'back-court', parallax: 0.03 },
    grade: {
      multiply: ['court', 0.06],
      sun: ['sunRim', 0.12],
      phaseTwo: { multiply: ['blaze', 0.2], sun: ['sunRim', 0.32] },
    },
    layers: [
      smoke('court-smoke'),
      { name: 'court-towers', parallax: 0.3, anchor: 'zone', once: true, fade: true },
    ],
    fronts: [],
    ambient: COURT_AIR,
    phaseTwo: COURT_BLAZE,
    afterBoss: [COURT_SUNRISE, ...COURT_AFTER, BASKET_SMOKE],
    daybreak: COURT_DAYBREAK,
  },
};
