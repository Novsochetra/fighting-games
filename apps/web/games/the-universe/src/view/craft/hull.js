import { GRAPHITE, NAVY, RUBBER, SCREEN_BLUE, SLATE } from '../../art/model-colors.js';
import { box, moved } from '../sculpt/plates.js';
import { around, seam } from '../sculpt/seams.js';
import { band, patch, strapProfile, wrap } from '../sculpt/shapes.js';
import { spotOn } from '../sculpt/skins.js';
import { between } from '../sculpt/vectors.js';
import { hull } from './hull-skins.js';
import { SEAM_WIDTH, mirroredOutline, sided } from './outlines.js';

const KEEL = [
  [0.3, 6.5],
  [0.78, 5.2],
  [1.1, 3.6],
  [1.36, 1.4],
  [1.42, -2],
  [1.2, -4.6],
];
const KEEL_RIDGE = [
  [0.3, 5],
  [0.52, 3],
  [0.62, -1],
  [0.5, -4.2],
];
const LAMP_FRAME = [
  [0.312, 3.7],
  [0.312, 2.2],
  [0.278, 2.05],
  [0.268, 3.5],
];
const LAMP = [
  [0.3, 3.25],
  [0.3, 2.45],
  [0.284, 2.4],
  [0.284, 3.2],
];

const lineAlong = (skin, turn, [from, to], steps = 14) =>
  between(from, to, steps).map((along) => spotOn(skin, turn, along));

function sculptShell(clay) {
  const shell = (from, to, steps) => wrap(clay, hull.round, { from, to, steps, sides: 28 });

  clay.paint('paint', NAVY);
  shell(6.94, 6.5, 4);
  clay.paint('cloth');
  shell(6.5, -5.19, 22);
  clay.paint('stripe');
  band(clay, around(hull.round, 6.36, 28), strapProfile(0.26, 0.03, 0.02), { isClosed: true });

  for (const along of [5.35, -1.1, -3.1]) {
    seam(clay, around(hull.round, along, 28), { isClosed: true, width: SEAM_WIDTH });
  }
}

function sculptBelly(clay) {
  clay.paint('paint', SLATE);
  patch(clay, hull.below, mirroredOutline(KEEL), { rise: 0.06, bevel: 0.05, rings: 4 });
  clay.paint('paint', GRAPHITE);
  patch(clay, hull.below, mirroredOutline(KEEL_RIDGE), { rise: 0.13, bevel: 0.05, rings: 3 });

  clay.paint('lamp', SCREEN_BLUE);
  for (const along of [-1.4, -1.95, -2.5]) {
    patch(clay, hull.below, moved(box(0.62, 0.24, 0.06), 0, along), {
      rise: 0.17,
      bevel: 0.02,
      rings: 1,
      pieces: 1,
    });
  }
}

function sculptFlank(clay, side) {
  clay.paint('stripe');
  band(clay, lineAlong(hull.round, side * 0.215, [6.3, 1.2]), strapProfile(0.17, 0.05, 0.03));
  clay.paint('paint', NAVY);
  band(clay, lineAlong(hull.round, side * 0.292, [5.9, 1.2]), strapProfile(0.3, 0.05, 0.03));

  clay.paint('paint', RUBBER);
  patch(clay, hull.round, sided(LAMP_FRAME, side), { rise: 0.08, bevel: 0.04, rings: 1 });
  clay.paint('lamp', SCREEN_BLUE);
  patch(clay, hull.round, sided(LAMP, side), { rise: 0.1, bevel: 0.02, rings: 1, pieces: 2 });
}

export function sculptHull(clay) {
  sculptShell(clay);
  sculptBelly(clay);
  sculptFlank(clay, -1);
  sculptFlank(clay, 1);
}
