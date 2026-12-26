import { NAVY, RUBBER, SCREEN_BLUE, SLATE } from '../../art/model-colors.js';
import { NOZZLE, PARTS, nozzleAim, nozzleRoot } from './joints.js';
import { board, box, moved, plate } from '../sculpt/plates.js';
import { seam } from '../sculpt/seams.js';
import { band, strapProfile, wrap } from '../sculpt/shapes.js';
import { laid, limbSkin, spotOn } from '../sculpt/skins.js';
import { add, cross, unit } from '../sculpt/vectors.js';

const BEHIND = [0, 0, -1];

const frame = limbSkin(
  [
    [1.0, 0.15, 0.055],
    [1.025, 0.178, 0.068],
    [1.09, 0.19, 0.072],
    [1.33, 0.19, 0.072],
    [1.395, 0.172, 0.068],
    [1.425, 0.14, 0.052],
  ].map(([y, wide, front]) => ({ y, wide, front, depth: -0.2, square: 5 })),
);

const shell = limbSkin(
  [
    [1.012, 0.1, 0.05],
    [1.03, 0.135, 0.075],
    [1.075, 0.158, 0.092],
    [1.2, 0.164, 0.098],
    [1.33, 0.158, 0.092],
    [1.4, 0.128, 0.076],
    [1.432, 0.1, 0.052],
  ].map(([y, wide, front]) => ({ y, wide, front, depth: -0.252, square: 4.5 })),
);

function sculptBody(clay) {
  clay.paint('paint', SLATE);
  wrap(clay, frame, { from: 1.0, to: 1.425, steps: 11, sides: 28 });
  clay.paint('cloth');
  wrap(clay, shell, { from: 1.012, to: 1.432, steps: 13, sides: 32 });
  lid(clay, shell, 1.432);
  lid(clay, shell, 1.012);

  const groove = [
    [-0.1, 1.366],
    [-0.055, 1.345],
    [0.055, 1.345],
    [0.1, 1.366],
  ];
  const back = board({ at: [0, 0, -0.344], facing: BEHIND });
  seam(
    clay,
    groove.map(([x, y]) => spotOn(back, x, y)),
  );
}

function lid(clay, skin, height) {
  const [x, y, depth] = skin.core(0, height);
  const isTop = height > 1.2;
  const place = board({
    at: [x, y - (isTop ? 0.006 : -0.006), depth],
    facing: [0, isTop ? 1 : -1, 0],
    up: [0, 0, 1],
  });

  plate(clay, place, box(0.17, 0.08, 0.016), { depth: 0.008, bevel: 0.008 });
}

function sculptScreen(clay) {
  const back = board({ at: [0, 1.135, -0.335], facing: BEHIND });

  clay.paint('paint', SLATE);
  plate(clay, back, box(0.142, 0.17, 0.022), { depth: 0.024, bevel: 0.01 });
  clay.paint('paint', NAVY);
  plate(clay, back, box(0.112, 0.136, 0.012), { depth: 0.03, bevel: 0.004 });
  clay.paint('lamp', SCREEN_BLUE);

  for (const height of [-0.033, 0, 0.033]) {
    plate(clay, back, moved(box(0.062, 0.015, 0.004), 0, height), { depth: 0.034, bevel: 0.002 });
  }
}

function sculptTrim(clay) {
  clay.paint('stripe');
  const handle = [
    [0, 1.33],
    [0, 1.375],
    [0, 1.41],
    [0, 1.436],
  ].map(([, height], i) => ({
    at: [0, height + (i === 3 ? 0.004 : 0), [-0.343, -0.334, -0.316, -0.27][i]],
    out: [
      [0, 0.1, -1],
      [0, 0.35, -0.94],
      [0, 0.7, -0.7],
      [0, 1, -0.05],
    ][i],
  }));
  band(clay, handle, strapProfile(0.11, 0.022, 0.012));

  for (const side of [-1, 1]) {
    const flank = board({ at: [side * 0.158, 1.262, -0.27], facing: [side, 0, -0.12] });
    clay.paint('stripe');
    plate(clay, flank, box(0.08, 0.115, 0.014), { depth: 0.018, bevel: 0.007 });
    plate(
      clay,
      board({ at: [side * 0.12, 1.07, -0.328], facing: [side * 0.5, 0, -1] }),
      box(0.03, 0.036, 0.006),
      { depth: 0.018, bevel: 0.005 },
    );
    clay.paint('paint', SLATE);
    plate(
      clay,
      board({ at: [side * 0.16, 1.13, -0.27], facing: [side, 0, 0] }),
      box(0.05, 0.075, 0.01),
      { depth: 0.012, bevel: 0.004 },
    );
  }
}

function aimed(side) {
  const root = nozzleRoot(side);
  const aim = nozzleAim(side);
  const back = unit(cross([1, 0, 0], aim));
  const right = cross(aim, back);

  return ([across, along, behind]) => add(add(add(root, right, across), aim, along), back, behind);
}

function sculptNozzle(clay, side) {
  const { long } = NOZZLE;
  const ring = (y, wide) => ({ y, wide });
  const bell = limbSkin([
    ring(-0.02, 0.03),
    ring(0.012, 0.035),
    ring(0.03, 0.041),
    ring(long - 0.004, 0.063),
    ring(long, 0.058),
    ring(long + 0.001, 0.054),
  ]);

  clay.paint('paint', RUBBER);
  wrap(clay, laid(bell, aimed(side)), { from: -0.02, to: long, steps: 6, sides: 16 });
}

export function sculptPack(clay) {
  clay.hold(PARTS.body);
  sculptBody(clay);
  sculptScreen(clay);
  sculptTrim(clay);
  sculptNozzle(clay, -1);
  sculptNozzle(clay, 1);
}
