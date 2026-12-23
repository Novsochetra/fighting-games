import { AP_COLORS } from '../../art/ap-colors.js';
import { AP_EYES } from '../../data/ap-eyes.js';
import { PIXEL, snap } from '../fx/fine-pixels.js';
import { drawHalo } from '../fx/ghost-glow.js';
import { drawEnemyFrame } from './enemy-sprites.js';
import { recolouring } from './recolour.js';

const [, , GLOW, HEART] = AP_COLORS.turned;
const JADE = recolouring('jade', AP_COLORS.turnedInks);
const IRIS = { lit: 4, heart: 2, wide: 5, alpha: 0.75 };

export function eyesOf({ frame, x, y, facing, size }) {
  const [strip, index] = frame;
  const eyes = AP_EYES[strip]?.[index];
  if (!eyes) {
    return [];
  }

  const [ahead, down, far] = eyes;

  return (far ? [ahead, ahead + far] : [ahead]).map((off) => ({
    x: x + facing * off * size * PIXEL,
    y: y + down * size * PIXEL,
  }));
}

function drawIris(painter, { x, y }, alpha) {
  const { context } = painter;
  drawHalo(painter, { x, y, wide: IRIS.wide, alpha: IRIS.alpha * alpha, hue: 'turned' });
  context.globalAlpha = alpha;
  for (const [pixels, color] of [
    [IRIS.lit, GLOW],
    [IRIS.heart, HEART],
  ]) {
    const wide = pixels * PIXEL;
    context.fillStyle = color;
    context.fillRect(snap(x - wide / 2), snap(y - wide / 2), wide, wide);
  }

  context.globalAlpha = 1;
}

// what the second half of the fight does to her: jade in her hair, and in her eyes a light that stays
export function drawTurned(painter, sheets, { at, turned }) {
  painter.alpha(turned);
  drawEnemyFrame(painter, sheets, { ...at, recolour: JADE });
  painter.alpha(1);
  eyesOf(at).forEach((eye) => drawIris(painter, eye, turned));
}
