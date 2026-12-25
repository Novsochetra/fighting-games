import { NAVY, RUBBER, SCREEN_BLUE } from '../../art/model-colors.js';
import { board, box, plate } from '../sculpt/plates.js';
import { patch, wrap } from '../sculpt/shapes.js';
import { pod } from './hull-skins.js';

const PANEL = [
  [-0.06, -1.25],
  [-0.06, -3.2],
  [0.06, -3.2],
  [0.06, -1.25],
];

function sculptEnd(clay, side, [along, way]) {
  const end = board({ at: [side * 7.42, 0.17, along], facing: [0, 0, way] });

  clay.paint('paint', RUBBER);
  plate(clay, end, box(0.26, 0.56, 0.06), { depth: 0.09, bevel: 0.03 });
  clay.paint('lamp', SCREEN_BLUE);
  plate(clay, end, box(0.14, 0.4, 0.04), { depth: 0.12, bevel: 0.02 });
}

export function sculptPod(clay, side) {
  const skin = pod(side);

  clay.paint('paint', NAVY);
  wrap(clay, skin, { from: -0.76, to: -3.74, steps: 8, sides: 24 });
  clay.paint('stripe');

  for (const turn of [0, side * 0.25]) {
    const panel = PANEL.map(([share, along]) => [turn + share, along]);
    patch(clay, skin, panel, { rise: 0.05, bevel: 0.03, rings: 1 });
  }

  sculptEnd(clay, side, [-3.68, -1]);
  sculptEnd(clay, side, [-0.82, 1]);
}
