import { GRAPHITE, NAVY, SLATE } from '../../art/model-colors.js';
import { sculptEar } from './ear.js';
import { back, front, shell } from './head-skins.js';
import { box, moved } from '../sculpt/plates.js';
import { NECK, PARTS } from './joints.js';
import { band, patch, strapProfile, wrap } from '../sculpt/shapes.js';
import { limbSkin, raised, spotOn } from '../sculpt/skins.js';
import { between, loop } from '../sculpt/vectors.js';
import { around, seam } from '../sculpt/seams.js';

const VISOR = [
  [0, 0.149],
  [0.11, 0.132],
  [0.181, 0.071],
  [0.203, -0.013],
  [0.189, -0.089],
  [0.149, -0.144],
  [0.095, -0.164],
  [0, -0.17],
  [-0.095, -0.164],
  [-0.149, -0.144],
  [-0.189, -0.089],
  [-0.203, -0.013],
  [-0.181, 0.071],
  [-0.11, 0.132],
];

const spotsRound = (skin, outline, steps) =>
  loop(outline, steps).map(([x, y]) => spotOn(skin, x, y));

function sculptShell(clay) {
  clay.paint('cloth');
  wrap(clay, shell, { from: 0.004, to: 0.86, steps: 18, sides: 34 });

  for (const turn of [0.31, 0.69]) {
    seam(
      clay,
      between(0.09, 0.74, 14).map((roll) => spotOn(shell, turn, roll)),
    );
  }

  seam(
    clay,
    between(0.155, 0.845, 22).map((turn) => spotOn(shell, turn, 0.27)),
  );
}

function sculptVisor(clay) {
  clay.paint('cloth');
  const rim = VISOR.map(([x, y]) => [x * 1.13, y * 1.13]);
  band(clay, spotsRound(front, rim, 40), strapProfile(0.046, 0.015, 0.009), { isClosed: true });
  clay.paint('paint', GRAPHITE);
  band(clay, spotsRound(front, VISOR, 40), strapProfile(0.036, 0.026, 0.01), { isClosed: true });

  clay.paint('glass');
  patch(clay, front, loop(VISOR, 40), {
    rise: 0.016,
    bevel: 0.002,
    rings: 6,
    dome: 0.026,
    pieces: 1,
  });
}

function sculptJaw(clay) {
  clay.paint('cloth');
  const chin = [0.875, 0.925, 0.97, 1.03, 1.075, 1.125].map((turn) => spotOn(shell, turn, 0.775));
  band(clay, chin, strapProfile(0.05, 0.022, 0.01));

  for (const side of [-1, 1]) {
    clay.paint('paint', NAVY);
    const vent = moved(box(0.044, 0.026, 0.008), side * 0.1, -0.2);
    patch(clay, front, vent, { rise: 0.026, bevel: 0.004, rings: 1 });
  }
}

function sculptCrest(clay) {
  // its two ends sink into the shell, so the crest slopes down to it
  const spine = (from, to, sunk) =>
    between(from, to, 10).map((roll, i, { length }) => {
      const isEnd = i === 0 || i === length - 1;

      return raised(spotOn(shell, roll < 0 ? 0 : 0.5, Math.abs(roll)), isEnd ? -sunk : 0);
    });

  clay.paint('paint', GRAPHITE);
  band(clay, spine(-0.235, 0.215, 0.012), strapProfile(0.106, 0.01));
  clay.paint('stripe');
  band(clay, spine(-0.21, 0.19, 0.03), strapProfile(0.088, 0.036, 0.02));
}

function sculptBack(clay) {
  clay.paint('cloth');
  const panel = [
    [0.09, 0.105],
    [0.128, 0.05],
    [0.118, -0.075],
    [0.085, -0.115],
    [-0.085, -0.115],
    [-0.118, -0.075],
    [-0.128, 0.05],
    [-0.09, 0.105],
  ];
  patch(clay, back, panel, { rise: 0.009, bevel: 0.008, rings: 3 });

  clay.paint('paint', SLATE);
  patch(clay, back, moved(box(0.056, 0.012, 0.004), 0, 0.066), {
    rise: 0.012,
    bevel: 0.002,
    rings: 1,
  });
  patch(clay, back, moved(box(0.13, 0.01, 0.004), 0, -0.088), {
    rise: 0.012,
    bevel: 0.002,
    rings: 1,
  });
}

function sculptCollar(clay) {
  clay.paint('paint', NAVY);
  const skin = limbSkin([
    { y: 1.36, wide: 0.15, front: 0.125 },
    { y: 1.4, wide: 0.15, front: 0.128 },
    { y: 1.44, wide: 0.138, front: 0.122 },
    { y: 1.5, wide: 0.13, front: 0.118 },
  ]);
  wrap(clay, skin, { from: 1.36, to: 1.5, steps: 4, sides: 24 });

  clay.paint('paint', GRAPHITE);
  band(clay, around(skin, 1.405, 24), strapProfile(0.042, 0.014), { isClosed: true });
}

export function sculptHelmet(clay) {
  clay.hold(PARTS.head, { pivot: NECK });
  sculptCollar(clay);
  sculptShell(clay);
  sculptVisor(clay);
  sculptJaw(clay);
  sculptCrest(clay);
  sculptBack(clay);
  sculptEar(clay, -1);
  sculptEar(clay, 1);
}
