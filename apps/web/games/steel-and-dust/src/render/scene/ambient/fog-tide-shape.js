import { clamp } from '../../../lib/math.js';

export const TIDE = { warn: 40, roll: 90, back: 120 };

const easeOut = (share) => 1 - (1 - share) ** 3;

export function tideReach({ period, hold, offset = 0 }, tick) {
  const time = (((tick + offset) % period) + period) % period;
  const rollIn = time - TIDE.warn;
  if (rollIn < 0) {
    return 0;
  }

  if (rollIn < TIDE.roll) {
    return easeOut(rollIn / TIDE.roll);
  }

  const held = rollIn - TIDE.roll;
  if (held < hold) {
    return 1;
  }

  return clamp(1 - (held - hold) / TIDE.back, 0, 1);
}

// round lobes and a slow bob, so the front's edge billows rather than stands straight
export function tideBulge(row, tick) {
  const lobes = 10 * Math.abs(Math.sin(row * 0.075 + 0.6)) + 4 * Math.sin(row * 0.21 + 1.7);

  return Math.round(-lobes + 2 * Math.sin((tick * Math.PI * 2) / 120));
}

export function drawDisc(painter, { x, y, radius, row = 2 }) {
  for (let dy = -radius; dy < radius; dy += row) {
    const half = Math.round(Math.sqrt(radius ** 2 - dy ** 2));
    painter.rect(Math.round(x - half), Math.round(y + dy), half * 2, row);
  }
}
