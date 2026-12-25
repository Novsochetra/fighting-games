import { ENGINE_CORE, ENGINE_RING, GRAPHITE, NAVY, RUBBER } from '../../art/model-colors.js';
import { board, plate, round } from '../sculpt/plates.js';
import { around } from '../sculpt/seams.js';
import { band, strapProfile, wrap } from '../sculpt/shapes.js';
import { laid, limbSkin } from '../sculpt/skins.js';

export const ENGINES = [
  { x: 0, y: 0.42, end: -6.45, size: 1.12 },
  { x: -1.62, y: -0.86, end: -5.95, size: 0.88 },
  { x: 1.62, y: -0.86, end: -5.95, size: 0.88 },
];

const BELL = [
  [1.95, 0.72],
  [1.6, 0.9],
  [1.05, 0.97],
  [0.95, 0.9],
  [0.82, 0.9],
  [0.74, 1],
  [0.2, 1.02],
  [0.02, 0.95],
  [0, 0.86],
];

const THROAT = [
  [0, 0.86],
  [0.06, 0.8],
  [0.3, 0.68],
  [0.42, 0.62],
];

function tubeSkin({ x, y, end, size }, rows) {
  const rings = rows.map(([ahead, wide]) => ({
    y: end + ahead * size,
    x,
    depth: y,
    wide: wide * size,
  }));

  return laid(limbSkin(rings), ([across, along, up]) => [across, up, along]);
}

function sculptEngine(clay, engine) {
  const { x, y, end, size } = engine;
  const bell = tubeSkin(engine, BELL);

  clay.paint('paint', NAVY);
  wrap(clay, bell, { from: end + 1.95 * size, to: end + 0.001, steps: 20, sides: 28 });
  clay.paint('paint', RUBBER);
  band(clay, around(bell, end + 1.32 * size, 28), strapProfile(0.2, 0.07), { isClosed: true });
  clay.paint('paint', GRAPHITE);
  band(clay, around(bell, end + 0.12 * size, 28), strapProfile(0.14, 0.05), { isClosed: true });

  const throat = tubeSkin(engine, THROAT);
  const disc = board({ at: [x, y, end + 0.36 * size], facing: [0, 0, -1] });
  clay.hold(0, { bend: () => 1 });
  clay.paint('lamp', ENGINE_RING);
  wrap(clay, throat, { from: end + 0.001, to: end + 0.42 * size, steps: 4, sides: 28 });
  plate(clay, disc, round(0.66 * size, 28), { depth: 0.02, bevel: 0.01 });
  clay.paint('lamp', ENGINE_CORE);
  plate(clay, disc, round(0.4 * size, 28), { depth: 0.1, bevel: 0.06, dome: 0.05 });
  clay.hold(0);
}

function sculptKeelFin(clay) {
  const ring = (y, depth, front, wide) => ({ y, depth, front, wide, square: 2.2 });
  const fin = limbSkin([
    ring(-0.5, -4.4, 1.5, 0.3),
    ring(-1.3, -4.7, 1.15, 0.24),
    ring(-2.3, -5.25, 0.5, 0.13),
    ring(-2.4, -5.3, 0.3, 0.06),
  ]);

  clay.paint('paint', NAVY);
  wrap(clay, fin, { from: -0.5, to: -2.4, steps: 7, sides: 16 });
}

export function sculptEngines(clay) {
  ENGINES.forEach((engine) => sculptEngine(clay, engine));
  sculptKeelFin(clay);
}
