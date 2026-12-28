import { BC_BOAT_COLORS as COLORS } from '../../../art/banteay-chhmar-boat-colors.js';
import { VIEW_HEIGHT } from '../../../config.js';
import { flicker } from '../../fx/fine-pixels.js';

export function drawFoamLine(painter, { from, to, row, tick }) {
  const shift = Math.floor(tick / 7);
  painter.use(COLORS.foam).alpha(0.75);
  for (let x = Math.round(from); x < to; x += 1) {
    const beat = (x + shift) % 9;
    if (beat < 4 && flicker(x + shift, 3) > 0.2) {
      painter.rect(x, row + (beat === 0 ? 1 : 0), 1, 1);
    }
  }

  painter.alpha(1);
}

export function drawBrokenMirror(painter, { from, to, row, tick }) {
  for (let step = 0; row + step * 2 < VIEW_HEIGHT && step < 6; step += 1) {
    const y = row + step * 2;
    const long = 13 - step * 2;
    const sway = Math.round(Math.sin(tick / 23 + step * 1.9) * 2);
    painter.use(step % 2 ? COLORS.mirrorLit : COLORS.mirrorShade).alpha(0.62 - step * 0.08);
    for (let x = from + step * 6; x < to - step * 6 - long; x += 17) {
      painter.rect(
        x + sway + Math.round(flicker(step, Math.round((x - from) / 17)) * 6),
        y,
        long,
        1,
      );
    }
  }

  painter.alpha(1);
}

// `way` is 1 toward the right
export function drawBowWave(painter, { x, row, way, tick }) {
  const lap = (tick >> 3) % 3;
  painter.use(COLORS.foam);
  for (let i = 0; i < 4; i += 1) {
    const back = x - way * (i * 7 + lap * 2);
    painter.alpha(0.9 - i * 0.2).rect(back - 2, row - 2 + i, 5, 1);
    painter.rect(back - way * 4, row + i, 3, 1);
  }

  painter.alpha(1);
}

export function drawWake(painter, { x, row, way, tick }) {
  painter.use(COLORS.ripple);
  for (let i = 0; i < 14; i += 1) {
    const far = i * 9 + ((tick >> 2) % 9);
    const long = 6 - (i >> 2);
    const at = x - way * far - (way > 0 ? long : 0);
    painter.alpha(Math.max(0, 0.7 - far / 180));
    painter.rect(at, row + (i >> 3), long, 1).rect(at - way * 4, row + 3 + (i >> 2), long, 1);
  }

  painter.alpha(1);
}

// `age` goes from 0 to 1
export function drawRing(painter, { x, row, age }) {
  const half = 2 + Math.round(age * 7);
  painter.use(COLORS.foam).alpha(0.8 * (1 - age));
  painter.rect(x - half, row, 2, 1).rect(x + half - 1, row, 2, 1);
  painter.rect(x - half + 3, row - 1, Math.max(1, half * 2 - 6), 1);
  painter.rect(x - half + 3, row + 1, Math.max(1, half * 2 - 6), 1);
  painter.alpha(1);
}
