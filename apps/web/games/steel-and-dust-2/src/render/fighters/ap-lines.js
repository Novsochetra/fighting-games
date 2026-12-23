import { AP_COLORS } from '../../art/ap-colors.js';
import { inLight } from '../fx/fine-pixels.js';
import { drawEnemyFrame } from './enemy-sprites.js';

// the pictures of her that are nothing but lines, by their strip: the last of her as she goes, the first as she comes
const LINED = { lightsOut: 8, falseLights: 4 };
const [, , PALE_JADE] = AP_COLORS.turned;
const STRENGTH = { least: 0.35, grows: 0.65 };

export const isLined = ([strip, index]) => LINED[strip] === index;

// they are light and only ever added: drawn as they are, they would be dark on the glow behind her
export function drawLines(painter, sheets, { at, share, turned }) {
  painter.alpha(STRENGTH.least + STRENGTH.grows * share);
  inLight(painter.context, () =>
    drawEnemyFrame(painter, sheets, turned ? { ...at, tint: PALE_JADE } : at),
  );
}
