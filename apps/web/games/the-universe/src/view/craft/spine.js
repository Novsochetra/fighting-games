import { GRAPHITE, RUBBER } from '../../art/model-colors.js';
import { board, box, moved, plate } from '../sculpt/plates.js';
import { seam } from '../sculpt/seams.js';
import { patch, wrap } from '../sculpt/shapes.js';
import { spotOn } from '../sculpt/skins.js';
import { between } from '../sculpt/vectors.js';
import { spine } from './hull-skins.js';
import { SEAM_WIDTH, mirroredOutline, sided } from './outlines.js';

const HOOD = [
  [0.6, -4.3],
  [0.84, -4.75],
  [0.84, -5.5],
];
const TAB = [
  [0.16, 0.95],
  [0.18, -0.1],
  [0.215, -0.1],
  [0.2, 0.95],
];

function sculptVent(clay) {
  const top = spotOn(spine.above, 0, -2.3);
  const place = board({ at: top.at, facing: top.out, up: [0, 0, 1] });

  clay.paint('paint', GRAPHITE);
  plate(clay, place, box(0.8, 1, 0.12), { depth: 0.05, bevel: 0.05 });
  clay.paint('paint', RUBBER);

  for (const height of [-0.3, -0.1, 0.1, 0.3]) {
    plate(clay, place, moved(box(0.56, 0.11, 0.03), 0, height), { depth: 0.07, bevel: 0.015 });
  }
}

export function sculptSpine(clay) {
  clay.paint('cloth');
  wrap(clay, spine.round, { from: 1.69, to: -5.74, steps: 18, sides: 26 });

  for (const along of [-0.35, -3.7]) {
    const across = between(-0.92, 0.92, 12).map((x) => spotOn(spine.above, x, along));
    seam(clay, across, { width: SEAM_WIDTH });
  }

  sculptVent(clay);

  clay.paint('stripe');
  patch(clay, spine.above, mirroredOutline(HOOD), { rise: 0.1, bevel: 0.06, rings: 3 });
  patch(clay, spine.round, sided(TAB, -1), { rise: 0.05, bevel: 0.03, rings: 1 });
  patch(clay, spine.round, TAB, { rise: 0.05, bevel: 0.03, rings: 1 });
}
