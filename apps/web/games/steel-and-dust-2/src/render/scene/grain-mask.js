import { VIEW_HEIGHT } from '../../config.js';
import { thresholdAt } from './dither-edge.js';

const masks = new Map();

const fraction = (value) => value - Math.floor(value);
const smooth = (share) => share * share * (3 - 2 * share);
const cornerOf = (column, row) => fraction(Math.sin(column * 127.1 + row * 311.7) * 43758.5453);

function cloudAt(x, y, { wide, tall }) {
  const column = Math.floor(x / wide);
  const row = Math.floor(y / tall);
  const across = smooth(fraction(x / wide));
  const down = smooth(fraction(y / tall));
  const between = (from, to, share) => from + (to - from) * share;
  const top = between(cornerOf(column, row), cornerOf(column + 1, row), across);
  const foot = between(cornerOf(column, row + 1), cornerOf(column + 1, row + 1), across);

  return between(top, foot, down);
}

// how early a pixel of the band goes over to the scene that comes: long rags of it, as wind draws a front out, each
// with a dithered edge. An even dither as wide as this lay on the sky like a sieve
const raggedAt = (x, y) =>
  0.62 * cloudAt(x, y, { wide: 64, tall: 11 }) +
  0.24 * cloudAt(x + 500, y + 90, { wide: 21, tall: 5 }) +
  0.14 * thresholdAt(x % 4, y % 4);

// whether the scene that comes in has this pixel of a band `width` wide
export const hasCome = (x, y, width) => {
  const share = (x + 0.5) / width;

  return raggedAt(x, y) * 0.66 + 0.17 < share;
};

// the pixels of a band that are not the scene's own, painted solid: laid over it as a stamp they are taken out again
export function grainMask(page, { width, keep }) {
  const key = `${width}-${keep}`;
  if (!masks.has(key)) {
    masks.set(key, paintMask(page, { width, keep }));
  }

  return masks.get(key);
}

function paintMask(page, { width, keep }) {
  const canvas = page.createElement('canvas');
  Object.assign(canvas, { width, height: VIEW_HEIGHT });
  const context = canvas.getContext('2d');

  for (let y = 0; y < VIEW_HEIGHT; y++) {
    for (let x = 0; x < width; x++) {
      if (hasCome(x, y, width) !== (keep === 'after')) {
        context.fillRect(x, y, 1, 1);
      }
    }
  }

  return canvas;
}
