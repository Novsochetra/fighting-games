import { SIGNAL_TYRANT_COLORS } from '../../../art/tyrant-colors.js';
import { ellipseRows, fillRows, fineRect, inLight } from '../../fx/fine-pixels.js';

const { heart, glow, light, ember, deep } = SIGNAL_TYRANT_COLORS;
// the light that lies round a lamp, from the widest step in: each is so weak that no edge shows
const HALO = [
  [1, 0.05, deep],
  [0.86, 0.06, deep],
  [0.73, 0.07, deep],
  [0.61, 0.08, ember],
  [0.49, 0.09, ember],
  [0.38, 0.1, ember],
  [0.27, 0.12, light],
  [0.16, 0.14, light],
];
const BEATS = 0.12;
const CROWN = { rx: 62, ry: 22 };
const MAST = { rx: 15, ry: 15 };
const SIGNAL_TOP = -60;

function halo(context, { x, y, rx, ry, strength }) {
  for (const [wide, alpha, ink] of HALO) {
    context.globalAlpha = alpha * strength;
    context.fillStyle = ink;
    fillRows(context, { x, y, rows: ellipseRows(rx * wide, ry * wide) });
  }
}

function beam(context, { x, y, strength }) {
  context.globalAlpha = 0.45 * strength;
  context.fillStyle = light;
  fineRect(context, { x: x - 1, y: SIGNAL_TOP, width: 2, height: y - SIGNAL_TOP });
  context.globalAlpha = 0.8 * strength;
  context.fillStyle = glow;
  fineRect(context, { x: x - 0.25, y: SIGNAL_TOP, width: 0.5, height: y - SIGNAL_TOP });
}

// his ship burns brighter when he calls it: its crown in the dig and the two masts
export function drawShip({ context }, { crown, masts, places, time }) {
  const beat = 0.84 + Math.sin(time * BEATS) * 0.16;
  inLight(context, () => {
    if (crown > 0.03) {
      halo(context, { ...places.crown, ...CROWN, strength: crown * beat });
    }

    for (const mast of masts > 0.03 ? places.masts : []) {
      beam(context, { ...mast, strength: masts * beat });
      halo(context, { ...mast, ...MAST, strength: Math.min(1, masts * 1.6) * beat });
    }
  });
  context.globalAlpha = 1;
}

export function drawKeeperEyes({ context }, { eyes, places: { keeper } }) {
  if (eyes <= 0) {
    return;
  }

  for (const { x, y } of keeper.eyes) {
    inLight(context, () => halo(context, { x, y, rx: 5.5, ry: 4.5, strength: eyes * 1.3 }));
    context.globalAlpha = eyes;
    context.fillStyle = heart;
    fineRect(context, { x: x - 1, y: y - 0.5, width: 2, height: 1 });
  }

  context.globalAlpha = 1;
}
