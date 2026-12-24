import { NAVY } from '../../art/model-colors.js';
import { board, box, plate } from '../sculpt/plates.js';
import { along } from '../sculpt/seams.js';
import { band, strapProfile } from '../sculpt/shapes.js';
import { spotOn } from '../sculpt/skins.js';
import { torso } from './torso-skin.js';
import { curve } from '../sculpt/vectors.js';

const STRAP = [
  [0.24, 0.99],
  [0.185, 1.12],
  [0.125, 1.22],
  [0.105, 1.31],
  [0.125, 1.372],
  [0.25, 1.408],
  [0.39, 1.36],
  [0.41, 1.28],
];

const BRACE = [
  [0.06, 1.17],
  [0.12, 1.1],
  [0.2, 1.04],
];

const PAD = [
  [0.103, 1.3],
  [0.112, 1.35],
  [0.145, 1.385],
  [0.18, 1.4],
];

const FRAME = [
  [0, 0.028],
  [0.037, 0.028],
  [0.037, 0],
  [0.037, -0.028],
  [0, -0.028],
  [-0.037, -0.028],
  [-0.037, 0],
  [-0.037, 0.028],
];

const over = (path, side, steps) =>
  along(
    torso,
    curve(path, steps).map(([turn, height]) => [turn * side, height]),
  );

function sculptBuckle(clay, side) {
  const { at, out } = spotOn(torso, 0.105 * side, 1.325);
  const buckle = board({ at, facing: out });
  const frame = FRAME.map(([x, y]) => spotOn(buckle, x, y));

  clay.paint('paint', NAVY);
  plate(clay, buckle, box(0.074, 0.054, 0.008), { depth: 0.026, bevel: 0.004 });
  clay.paint('stripe');
  band(clay, frame, strapProfile(0.015, 0.038, 0.005), { isClosed: true });
}

export function sculptHarness(clay, side) {
  clay.paint('paint', NAVY);
  band(clay, over(STRAP, side, 24), strapProfile(0.064, 0.015));
  band(clay, over(BRACE, side, 8), strapProfile(0.046, 0.013));
  clay.paint('stripe');
  band(clay, over(PAD, side, 8), strapProfile(0.072, 0.023));

  sculptBuckle(clay, side);
}
