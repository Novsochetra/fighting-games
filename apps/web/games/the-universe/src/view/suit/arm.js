import { NAVY, SLATE } from '../../art/model-colors.js';
import { smooth } from '../../sim/core.js';
import { ELBOW, PARTS, SHOULDER, mirrored } from './joints.js';
import { sculptGlove } from './glove.js';
import { around, seam } from '../sculpt/seams.js';
import { band, patch, strapProfile, wrap } from '../sculpt/shapes.js';
import { limbSkin } from '../sculpt/skins.js';

const ring =
  (side) =>
  (y, x, wide, front = wide) => ({ y, x: side * x, wide, front, square: 2.2 });

const upperRings = (side) => {
  const at = ring(side);

  return [
    at(1.412, 0.222, 0.002),
    at(1.402, 0.226, 0.05),
    at(1.37, 0.24, 0.086, 0.09),
    at(1.32, 0.262, 0.104, 0.108),
    at(1.26, 0.282, 0.102, 0.108),
    at(1.2, 0.297, 0.093, 0.1),
    at(1.14, 0.312, 0.088, 0.093),
    at(1.115, 0.319, 0.074, 0.08),
  ];
};

const lowerRings = (side) => {
  const at = ring(side);

  return [
    at(1.108, 0.323, 0.06),
    at(1.1, 0.325, 0.082, 0.086),
    at(1.06, 0.332, 0.089, 0.094),
    at(0.98, 0.342, 0.09, 0.094),
    at(0.915, 0.348, 0.084, 0.088),
    at(0.892, 0.35, 0.078, 0.082),
    at(0.884, 0.35, 0.056, 0.06),
  ];
};

const sleeveRings = (side) => {
  const at = ring(side);

  return [at(1.17, 0.304, 0.07), at(1.1, 0.325, 0.077), at(1.05, 0.334, 0.07)];
};

function sculptUpper(clay, side) {
  const skin = limbSkin(upperRings(side));

  clay.paint('cloth');
  wrap(clay, skin, { from: 1.411, to: 1.116, steps: 15, sides: 20 });

  const outer = side * 0.25;
  const cap = [
    [-0.11, 1.365],
    [0.11, 1.365],
    [0.14, 1.32],
    [0.1, 1.262],
    [-0.1, 1.262],
    [-0.14, 1.32],
  ];
  patch(
    clay,
    skin,
    cap.map(([turn, height]) => [outer + turn, height]),
    { rise: 0.01, bevel: 0.009, rings: 3 },
  );

  seam(clay, around(skin, 1.232), { isClosed: true });

  clay.paint('stripe');
  band(clay, around(skin, 1.163, 24), strapProfile(0.052, 0.014), { isClosed: true });
}

function sculptLower(clay, side) {
  const skin = limbSkin(lowerRings(side));

  clay.paint('cloth');
  wrap(clay, skin, { from: 1.107, to: 0.885, steps: 14, sides: 20 });
  seam(clay, around(skin, 1.045), { isClosed: true });

  const outer = side * 0.25;
  const guard = [
    [-0.1, 1.02],
    [0.1, 1.02],
    [0.12, 0.985],
    [0.1, 0.915],
    [-0.1, 0.915],
    [-0.12, 0.985],
  ];
  patch(
    clay,
    skin,
    guard.map(([turn, height]) => [outer + turn, height]),
    { rise: 0.011, bevel: 0.008, rings: 2 },
  );

  clay.paint('paint', SLATE);
  const slot = [
    [-0.055, 0.945],
    [0.055, 0.945],
    [0.055, 0.928],
    [-0.055, 0.928],
  ];
  patch(
    clay,
    skin,
    slot.map(([turn, height]) => [outer + turn, height]),
    { rise: 0.014, bevel: 0.002, rings: 1, pieces: 2 },
  );
}

export function sculptArm(clay, side) {
  const hold = (bend) => clay.hold(PARTS.arm, { side, pivot: mirrored(SHOULDER, side), bend });

  hold(() => 0);
  sculptUpper(clay, side);
  hold((height) => smooth(ELBOW[1] + 0.045, ELBOW[1] - 0.045, height));
  clay.paint('paint', NAVY);
  wrap(clay, limbSkin(sleeveRings(side)), { from: 1.17, to: 1.05, steps: 6, sides: 18 });
  hold(() => 1);
  sculptLower(clay, side);
  sculptGlove(clay, side);
}
