import { GRAPHITE, NAVY, RUBBER, SCREEN_BLUE, SLATE } from '../../art/model-colors.js';
import { board, box, plate } from '../sculpt/plates.js';
import { around, seam } from '../sculpt/seams.js';
import { patch, wrap } from '../sculpt/shapes.js';
import { shoulder } from './hull-skins.js';
import { SEAM_WIDTH, sided } from './outlines.js';

const UNDERSIDE = [
  [1.35, 0.9],
  [2.55, 0.5],
  [2.75, -3.3],
  [2.4, -4.5],
  [1.35, -4.5],
];
const LAMP_PANEL = [
  [1.9, -0.7],
  [2.62, -1],
  [2.7, -2.5],
  [2.05, -2.7],
];
const lampAt = (along) => [
  [2.12, along],
  [2.5, along - 0.12],
  [2.5, along - 0.36],
  [2.12, along - 0.24],
];
// round the body in turns, and along it
const HATCH = [
  [0.17, -3.05],
  [0.17, -4.25],
  [0.29, -4.25],
  [0.31, -3.05],
];

function sculptLamps(clay, above, side) {
  clay.paint('paint', GRAPHITE);
  patch(clay, above, sided(LAMP_PANEL, side), { rise: 0.06, bevel: 0.05 });
  clay.paint('lamp', SCREEN_BLUE);

  for (const along of [-1.35, -1.85]) {
    const lamp = sided(lampAt(along), side);
    patch(clay, above, lamp, { rise: 0.09, bevel: 0.02, rings: 1, pieces: 1 });
  }
}

export function sculptShoulder(clay, side) {
  const { round, above, below } = shoulder(side);

  clay.paint('cloth');
  wrap(clay, round, { from: 1.74, to: -4.94, steps: 17, sides: 24 });
  seam(clay, around(round, -0.3, 24), { isClosed: true, width: SEAM_WIDTH });

  const intake = board({ at: [side * 1.74, -0.12, 1.66] });
  clay.paint('paint', RUBBER);
  plate(clay, intake, box(0.6, 0.5, 0.12), { depth: 0.12, bevel: 0.03 });

  clay.paint('paint', SLATE);
  patch(clay, below, sided(UNDERSIDE, side), { rise: 0.05, bevel: 0.04, rings: 2 });
  sculptLamps(clay, above, side);

  clay.paint('paint', NAVY);
  patch(clay, round, sided(HATCH, side), { rise: 0.12, bevel: 0.06 });
}
