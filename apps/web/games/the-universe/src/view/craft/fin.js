import { NAVY } from '../../art/model-colors.js';
import { board, box, plate } from '../sculpt/plates.js';
import { band, patch, strapProfile, wrap } from '../sculpt/shapes.js';
import { limbSkin, spotOn } from '../sculpt/skins.js';
import { between } from '../sculpt/vectors.js';

const BLADE = [
  [0.5, 1.8, -3.2, 1.35, 0.17],
  [1.4, 2.15, -3.55, 1.15, 0.15],
  [3.7, 3.35, -5.15, 0.72, 0.09],
  [3.95, 3.48, -5.35, 0.6, 0.07],
];
const FOOT = [
  [0.4, 1.75, -3.15, 1.6, 0.36],
  [1.2, 2.05, -3.4, 1.42, 0.3],
  [1.62, 2.26, -3.68, 1.2, 0.2],
];
// how far back from the middle of a side, in turns, and how high
const STRIP = [
  [0.09, 1.75],
  [0.09, 3.3],
  [0.2, 3.3],
  [0.2, 1.75],
];

const finSkin = (rows, side) =>
  limbSkin(
    rows.map(([y, x, depth, front, wide]) => ({ y, x: side * x, depth, front, wide, square: 2.1 })),
  );

function sculptBlade(clay, side) {
  const blade = finSkin(BLADE, side);
  const tip = board({ at: blade.core(0, 3.93), facing: [side * 0.45, 1, 0], up: [0, 0, 1] });

  clay.paint('cloth');
  wrap(clay, blade, { from: 0.5, to: 3.95, steps: 8, sides: 16 });
  plate(clay, tip, box(0.16, 1.05, 0.05), { depth: 0.06, bevel: 0.03 });

  const back = between(1.7, 3.35, 5).map((height) => spotOn(blade, 0.5, height));
  clay.paint('stripe');
  band(clay, back, strapProfile(0.27, 0.1, 0.05));

  for (const [middle, way] of [
    [0.25, 1],
    [0.75, -1],
  ]) {
    const strip = STRIP.map(([turn, height]) => [middle + turn * way, height]);
    patch(clay, blade, strip, { rise: 0.02, bevel: 0.02, rings: 1 });
  }
}

export function sculptFin(clay, side) {
  sculptBlade(clay, side);
  clay.paint('paint', NAVY);
  wrap(clay, finSkin(FOOT, side), { from: 0.4, to: 1.62, steps: 5, sides: 18 });
}
