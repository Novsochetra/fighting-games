import { seededRandom } from '../../lib/random.js';
import { wrap } from '../../lib/scalar.js';
import { fractal } from '../noise.js';

const NOTHING = -400;

function spireOf(index, settings) {
  const { cells, salt, chance, wide, tall, zone } = settings;
  const random = seededRandom(index * 13 + salt);
  const x = ((index % cells) + 0.15 + random() * 0.7) / cells;
  const y = (Math.floor(index / cells) + 0.15 + random() * 0.7) / cells;
  const isThere = random() < chance && fractal(x, y, zone) > zone.above;

  return {
    x,
    y,
    radius: wide[0] + random() * (wide[1] - wide[0]),
    tall: isThere ? tall[0] + random() * (tall[1] - tall[0]) : 0,
  };
}

const nearest = (gap) => gap - Math.round(gap);

function riseOf({ x, y, radius, tall }, mapX, mapY) {
  const gapX = nearest(mapX - x) / radius;
  const gapY = nearest(mapY - y) / radius;
  const gap = gapX * gapX + gapY * gapY;

  return tall > 0 && gap < 1.4 ? tall * (1 - gap * gap * gap) : NOTHING;
}

// The table is made once, as this is asked for every spot of the land.
export function createSpires(settings) {
  const { cells, rim } = settings;
  const spires = Array.from({ length: cells * cells }, (_, index) => spireOf(index, settings));

  return (mapX, mapY) => {
    const homeX = Math.floor(mapX * cells);
    const homeY = Math.floor(mapY * cells);
    const near = Array.from(
      { length: 9 },
      (_, i) =>
        spires[
          wrap(homeY + Math.floor(i / 3) - 1, cells) * cells + wrap(homeX + (i % 3) - 1, cells)
        ],
    ).filter(({ tall }) => tall > 0);
    if (!near.length) {
      return NOTHING;
    }

    const x = mapX + fractal(mapX, mapY, { ...rim, salt: 811 }) * rim.reach;
    const y = mapY + fractal(mapX, mapY, { ...rim, salt: 853 }) * rim.reach;

    return near.reduce((highest, spire) => Math.max(highest, riseOf(spire, x, y)), NOTHING);
  };
}
