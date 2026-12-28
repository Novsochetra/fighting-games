import { VIEW_WIDTH } from '../../../config.js';
import { hashInt } from '../../../lib/math.js';
import { colorAt } from './by-phase.js';

const EDGE = 60;

// a thin streak of cloud is a few level rows, each a little shorter than the one under it or over it and
// set along by a few pixels, so it ends in steps and never in an upright line
export function streakRows({ width, rows = 3 }, seed) {
  const middle = (rows - 1) * 0.6;

  return Array.from({ length: rows }, (_, i) => {
    const cut = Math.round(Math.abs(i - middle) * width * 0.16) + (hashInt(seed * 7 + i) % 6);
    const set = (hashInt(seed * 13 + i) % 9) - 4;

    return { x: cut + set, y: i, width: Math.max(4, width - cut * 2) };
  });
}

export function streakAt({ x, width, speed = 0.02 }, tick) {
  const road = VIEW_WIDTH + width + EDGE;

  return Math.round((((x + tick * speed) % road) + road) % road) - width - EDGE / 2;
}

export function drawStreaks(context, streaks, { tick, phase, colors, alpha = 1 }) {
  const [body, lit] = [colorAt(colors.streak, phase), colorAt(colors.streakLit, phase)];
  streaks.forEach((streak, seed) => {
    const left = streakAt(streak, tick);
    streakRows(streak, seed + 1).forEach((row, i) => {
      context.globalAlpha = (streak.alpha ?? 0.7) * alpha;
      context.fillStyle = i ? body : lit;
      context.fillRect(left + row.x, streak.y + row.y, row.width, 1);
    });
  });
  context.globalAlpha = 1;
}
