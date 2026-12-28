import { HIVE_TITAN_COLORS } from '../../../art/hive-titan-colors.js';
import { ellipseRows, fillRows, inLight, steppedLevel } from '../../fx/fine-pixels.js';

// how strong the light of his throat is in each of his looks, and which light it is
const THROATS = {
  idle: [0, 0.5, 0.8],
  walk: [1.1, 0.9],
  attack: [1.1, 1.5],
  puff: [1.5],
  ko: [0, 1.7],
};
const RINGS = [
  [46, 0.05],
  [32, 0.08],
  [19, 0.12],
];
const FLICKERS = [0.86, 1, 1.12];

export function drawThroatLight(painter, { frame: [strip, index], x, y }, time) {
  const strength = THROATS[strip]?.[index];
  if (!strength) {
    return;
  }

  const { context } = painter;
  inLight(context, () => {
    context.fillStyle = strip === 'puff' ? HIVE_TITAN_COLORS.sun : HIVE_TITAN_COLORS.lit;
    for (const [half, alpha] of RINGS) {
      painter.alpha(alpha * strength * steppedLevel(FLICKERS, half, time >> 2));
      fillRows(context, { x, y, rows: ellipseRows(half, half) });
    }
  });
  painter.alpha(1);
}

const FLOOR_LIGHT = [0.2, 0.26, 0.32];

export function drawClawLight(painter, hand, { floor, time }) {
  const { context } = painter;
  inLight(context, () => {
    context.fillStyle = HIVE_TITAN_COLORS.lit;
    painter.alpha(steppedLevel(FLOOR_LIGHT, hand.side + 5, time >> 3));
    fillRows(context, { x: hand.x, y: floor, rows: ellipseRows(32, 2.5) });
    fillRows(context, { x: hand.x, y: floor, rows: ellipseRows(21, 1.5) });
    painter.alpha(0.1);
    fillRows(context, { x: hand.x, y: hand.y - 20, rows: ellipseRows(29, 23) });
    fillRows(context, { x: hand.x, y: hand.y - 20, rows: ellipseRows(16, 13) });
  });
  painter.alpha(1);
}
