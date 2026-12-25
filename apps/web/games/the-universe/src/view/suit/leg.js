import { GRAPHITE, NAVY, SLATE } from '../../art/model-colors.js';
import { smooth } from '../../sim/core.js';
import { sculptBoot } from './boot.js';
import { HIP, KNEE, PARTS, mirrored } from './joints.js';
import { board, box, moved, plate } from '../sculpt/plates.js';
import { along, around, seam } from '../sculpt/seams.js';
import { band, patch, strapProfile, wrap } from '../sculpt/shapes.js';
import { limbSkin } from '../sculpt/skins.js';
import { between } from '../sculpt/vectors.js';

const ring =
  (side) =>
  (y, wide, front = wide, depth = 0) => ({
    y,
    x: side * HIP[0],
    wide,
    front,
    depth,
    square: 2.3,
  });

const thighRings = (side) => {
  const at = ring(side);

  return [
    at(0.93, 0.05, 0.08),
    at(0.9, 0.082, 0.118),
    at(0.85, 0.108, 0.132),
    at(0.78, 0.115, 0.13),
    at(0.7, 0.112, 0.122),
    at(0.63, 0.105, 0.112),
    at(0.605, 0.1, 0.106),
    at(0.595, 0.074, 0.08),
  ];
};

const shinRings = (side) => {
  const at = ring(side);

  return [
    at(0.482, 0.07, 0.076),
    at(0.472, 0.096, 0.1),
    at(0.43, 0.109, 0.114, -0.006),
    at(0.36, 0.111, 0.118, -0.01),
    at(0.3, 0.106, 0.11, -0.006),
    at(0.272, 0.102, 0.105),
    at(0.264, 0.076, 0.08),
  ];
};

function sculptThigh(clay, side) {
  const skin = limbSkin(thighRings(side));

  clay.paint('cloth');
  wrap(clay, skin, { from: 0.929, to: 0.596, steps: 18, sides: 22 });

  const outer = side * 0.2;
  const guard = [
    [-0.1, 0.79],
    [0.1, 0.8],
    [0.125, 0.76],
    [0.1, 0.665],
    [-0.09, 0.655],
    [-0.12, 0.75],
  ];
  patch(
    clay,
    skin,
    guard.map(([turn, height]) => [outer + turn * side, height]),
    { rise: 0.01, bevel: 0.009, rings: 3 },
  );

  seam(clay, around(skin, 0.635, 22), { isClosed: true });
  seam(
    clay,
    along(
      skin,
      between(0.64, 0.84, 10).map((height) => [side * 0.48, height]),
    ),
  );
}

function sculptShin(clay, side) {
  const skin = limbSkin(shinRings(side));

  clay.paint('cloth');
  wrap(clay, skin, { from: 0.481, to: 0.265, steps: 14, sides: 22 });

  const guard = [
    [-0.12, 0.43],
    [0.12, 0.43],
    [0.15, 0.4],
    [0.115, 0.312],
    [-0.115, 0.312],
    [-0.15, 0.4],
  ];
  patch(clay, skin, guard, { rise: 0.012, bevel: 0.009, rings: 3 });

  seam(clay, around(skin, 0.296, 22), { isClosed: true });

  clay.paint('paint', SLATE);
  const slot = [
    [0.2, 0.375],
    [0.3, 0.375],
    [0.3, 0.358],
    [0.2, 0.358],
  ];
  patch(
    clay,
    skin,
    slot.map(([turn, height]) => [turn * side, height]),
    { rise: 0.004, bevel: 0.002, rings: 1, pieces: 2 },
  );
}

const PAD = [
  [0.04, 0.096],
  [0.076, 0.062],
  [0.076, -0.05],
  [0.044, -0.096],
  [-0.044, -0.096],
  [-0.076, -0.05],
  [-0.076, 0.062],
  [-0.04, 0.096],
];

function sculptKneePad(clay, side) {
  const [x, y] = mirrored(KNEE, side);
  const pad = board({ at: [x, y, 0.1], facing: [0, 0.02, 1] });

  clay.paint('paint', GRAPHITE);
  plate(clay, pad, PAD, { depth: 0.036, bevel: 0.018 });
  clay.paint('paint', NAVY);
  plate(
    clay,
    pad,
    PAD.map(([across, up]) => [across * 0.8, up * 0.82]),
    { depth: 0.046, bevel: 0.008 },
  );
  clay.paint('stripe');
  plate(clay, pad, moved(box(0.064, 0.016, 0.005), 0, 0.018), { depth: 0.053, bevel: 0.003 });
}

function sculptKnee(clay, side) {
  const at = ring(side);
  const skin = limbSkin([
    at(0.65, 0.085),
    at(0.56, 0.092, 0.096),
    at(0.5, 0.09, 0.094),
    at(0.43, 0.082),
  ]);

  clay.paint('paint', NAVY);
  wrap(clay, skin, { from: 0.65, to: 0.43, steps: 8, sides: 20 });
  band(clay, around(skin, 0.54, 20), strapProfile(0.05, 0.012), { isClosed: true });
}

export function sculptLeg(clay, side) {
  const hold = (bend) => clay.hold(PARTS.leg, { side, pivot: mirrored(HIP, side), bend });

  hold(() => 0);
  sculptThigh(clay, side);
  hold((height) => smooth(KNEE[1] + 0.06, KNEE[1] - 0.06, height));
  sculptKnee(clay, side);
  hold(() => 0.5);
  sculptKneePad(clay, side);
  hold(() => 1);
  sculptShin(clay, side);
  sculptBoot(clay, side);
}
