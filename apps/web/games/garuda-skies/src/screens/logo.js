import { heightOf, widthOf, write, writeRamp } from '../ui/lettering.js';
import { PAINT } from '../ui/paint.js';

const RAMP = [PAINT.bone, PAINT.gold, PAINT.orange, PAINT.rust];

function drawWing(pixels, { x, y, length, side }) {
  for (let i = 0; i < 4; i++) {
    const reach = Math.round(length * (1 - i * 0.24));
    const row = y + i * 4;
    const from = side < 0 ? x - reach : x;
    pixels.run(from - 1, row - 1, reach + 2, PAINT.ink);
    pixels.run(from - 1, row + 2, reach + 2, PAINT.ink);
    pixels.box([from, row, reach, 2], RAMP[i]);
  }
}

export function drawLogo(pixels, { x, y, size }) {
  const big = { x, size, align: 'center', gap: 1 };
  write(pixels, 'Garuda', { ...big, y: y + 3, color: PAINT.ink, edge: PAINT.ink, edgeSize: 3 });
  writeRamp(pixels, 'Garuda', { ...big, y, colors: RAMP });

  const lower = y + heightOf(size) + 9;
  const small = { x, y: lower, size: 3, gap: 4, align: 'center' };
  write(pixels, 'Skies', { ...small, color: PAINT.bone, edge: PAINT.ink, edgeSize: 2 });

  const half = widthOf('Skies', small) / 2 + 14;
  const length = widthOf('Garuda', big) / 2 - half;
  drawWing(pixels, { x: Math.round(x - half), y: lower + 3, length, side: -1 });
  drawWing(pixels, { x: Math.round(x + half), y: lower + 3, length, side: 1 });

  return lower + heightOf(3);
}
