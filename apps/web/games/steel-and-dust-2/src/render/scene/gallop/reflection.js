import { LAKE_SPRITES } from '../../../data/lake-sprites.js';
import { trait } from '../ambient/motion.js';

// a reflection lies on the water in strips; one in so many is lost to a ripple, and which goes slowly
// down it
const LOST = { every: 4, ticks: 9 };
// his own: how many rows each strip of him is high, from his hooves down, so no two cuts lie alike,
// and how much of the first and of the last is left, the lake's colour over the rest
const STRIPS = [2, 1, 2, 3, 1, 2, 1, 3, 2, 1, 2, 2, 1, 3, 1, 2];
const CLEAR = { first: 0.95, last: 0.3, rows: 28 };
const RAGGED = { salt: 1770, by: 1.6 };
const SWAY = { rows: 1.15, ticks: 0.13, least: 0.7, deeper: 0.13 };
// how long the water shakes after a hoof has struck it, and how much more
const SHAKES = { ticks: 14, more: 2.4 };

export const shakeOf = ({ struck }) => 1 + SHAKES.more * Math.max(0, 1 - struck / SHAKES.ticks);

export const isLost = (strip, tick) =>
  (strip + Math.floor(tick / LOST.ticks)) % LOST.every === LOST.every - 1;

export const slideOf = (strip, { tick, shake }) =>
  Math.round(
    Math.sin(strip * SWAY.rows + tick * SWAY.ticks) * (SWAY.least + strip * SWAY.deeper) * shake,
  );

export function stripsOf(rows) {
  const strips = [];
  for (let top = 0, i = 0; top < rows; i++) {
    const high = Math.min(STRIPS[i % STRIPS.length], rows - top);
    const clear = CLEAR.first + (CLEAR.last - CLEAR.first) * Math.min(1, top / CLEAR.rows);
    const aside = (trait(RAGGED.salt, i) - 0.5) * RAGGED.by;
    strips.push({ top, high, clear, aside });
    top += high;
  }

  return strips;
}

export function drawBroken(context, sheets, { name, frame, x, y, facing, tick, shake }) {
  if (!sheets?.ready[name]) {
    return;
  }

  const { frameWidth, frameHeight, anchorX, density = 1 } = LAKE_SPRITES[name];
  const width = frameWidth / density;
  const { globalAlpha } = context;

  context.save();
  context.translate(Math.round(x), y);
  context.scale(facing < 0 ? -1 : 1, 1);
  stripsOf(frameHeight / density).forEach(({ top, high, clear, aside }, i) => {
    if (!isLost(i, tick)) {
      const slid = Math.round(slideOf(i, { tick, shake }) + aside * (1 + top / 14));
      context.globalAlpha = globalAlpha * clear;
      context.drawImage(
        sheets.images[name],
        ...[frame * frameWidth, top * density, frameWidth, high * density],
        ...[slid - anchorX / density, top, width, high],
      );
    }
  });

  context.restore();
}
