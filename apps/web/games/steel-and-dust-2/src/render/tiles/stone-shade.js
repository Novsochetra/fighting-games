import { channels } from '../../lib/color.js';
import { clamp } from '../../lib/math.js';
import { tileHash } from './tile-cells.js';

// one step of a shade's strength to the next is traded a pixel at a time, so none of them shows
const STEP = 0.07;
const BAYER = [
  [0, 8, 2, 10],
  [12, 4, 14, 6],
  [3, 11, 1, 9],
  [15, 7, 13, 5],
];

// where it fades is not one line: every few rows, or columns, it gives way sooner or later
const COURSE = 5;
const STONE = 7;
const WANDER = 0.8;

const ENDS = [24, 24];
const BROW = 10;

const wander = (place, side) => ((tileHash(place, side) % 101) / 100 - 0.5) * WANDER;

// a side with no fade is whole right up to it
const shareOf = (depth, fade) => (fade ? depth / fade : Infinity);

// `alphas` are its strengths at even steps from its left end to its right
function alongAt({ alphas }, share) {
  const at = clamp(share, 0, 1) * (alphas.length - 1);
  const step = Math.min(Math.floor(at), Math.max(0, alphas.length - 2));
  const [here, next = here] = alphas.slice(step, step + 2);

  return here + (next - here) * (at - step);
}

// a big shade covers tens of thousands of pixels, and what it comes to at one hangs on its column and
// on its row apart, so each of those is worked out once
function columnOf({ from, to, top, bottom, alphas, ends = ENDS }, x) {
  const stone = Math.floor(x / STONE);

  return {
    strength: alongAt({ alphas }, (x - from) / Math.max(1, to - from)),
    left: shareOf(x + 0.5 - from, ends[0]),
    right: shareOf(to - x - 0.5, ends[1]),
    top: wander(stone, top),
    bottom: wander(stone, bottom),
  };
}

function rowOf({ from, to, top, bottom, brow = BROW, foot = 0 }, y) {
  const course = Math.floor(y / COURSE);

  return {
    left: wander(course, from),
    right: wander(course, to),
    top: shareOf(y + 0.5 - top, brow),
    bottom: shareOf(bottom - y - 0.5, foot),
  };
}

function shadeWhere(column, row) {
  const share = Math.min(
    column.left + row.left,
    column.right + row.right,
    column.top + row.top,
    column.bottom + row.bottom,
  );

  return column.strength * clamp(share, 0, 1);
}

export const shadeAt = (shade, x, y) => shadeWhere(columnOf(shade, x), rowOf(shade, y));

export function ditheredStep(alpha, x, y) {
  const level = alpha / STEP;
  const whole = Math.floor(level);

  return STEP * (whole + (level - whole > (BAYER[y & 3][x & 3] + 0.5) / 16 ? 1 : 0));
}

function darken(data, at, { alpha, keeps }) {
  for (let i = 0; i < 3; i++) {
    data[at + i] *= 1 - alpha * keeps[i];
  }
}

// darkens the stone in `pixels`, whose first one lies at (`left`, `top`) in the world, as a
// `multiply` of the shade's colour would; where no stone is, there is nothing to darken
export function shadePixels({ data, width, height }, { shade, color, left, top }) {
  const keeps = channels(color).map((channel) => 1 - channel / 255);
  const columns = Array.from({ length: width }, (_, i) => columnOf(shade, left + i));
  for (let y = 0; y < height; y++) {
    const row = rowOf(shade, top + y);
    for (let x = 0; x < width; x++) {
      const at = (y * width + x) * 4;
      const alpha = data[at + 3] && ditheredStep(shadeWhere(columns[x], row), left + x, top + y);
      if (alpha) {
        darken(data, at, { alpha, keeps });
      }
    }
  }
}
