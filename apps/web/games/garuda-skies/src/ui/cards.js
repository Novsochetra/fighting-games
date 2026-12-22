import { PAINT, withOpacity } from './paint.js';

const NOTCH = 7;
const PIPS = 5;

const notchAt = (row, height) => Math.max(0, NOTCH - row, 0) * (height > NOTCH * 2 ? 1 : 0);

export function drawCard(pixels, { x, y, width, height, line = PAINT.slate, grid = true }) {
  const fill = withOpacity(PAINT.night, 0.9);
  for (let row = 0; row < height; row++) {
    pixels.run(x, y + row, width - notchAt(row, height), fill);
  }

  if (grid) {
    const tint = withOpacity(PAINT.navy, 0.9);
    for (let column = 16; column < width - 8; column += 16) {
      for (let row = 3; row < height - 2; row += 4) {
        pixels.dot(x + column, y + row, tint);
      }
    }
  }

  outline(pixels, { x, y, width, height }, line);
}

export function outline(pixels, { x, y, width, height }, color) {
  const cut = notchAt(0, height);
  pixels.run(x, y, width - cut, color);
  pixels.box([x, y, 1, height], color);
  pixels.run(x, y + height - 1, width, color);
  pixels.box([x + width - 1, y + cut, 1, height - cut], color);
  pixels.line([x + width - 1 - cut, y], [x + width - 1, y + cut], color);
}

export function fillCut(pixels, { x, y, width, height }, color) {
  for (let row = 0; row < height; row++) {
    pixels.run(x, y + row, width - notchAt(row, height), color);
  }
}

const toneOf = (i, { filled, ghost, color }) => {
  if (i >= filled) {
    return PAINT.dusk;
  }

  return ghost > 0 && i >= ghost ? PAINT.teal : color;
};

export function drawPips(pixels, { x, y, filled, ghost = 0, color = PAINT.bone }) {
  for (let i = 0; i < PIPS; i++) {
    const left = x + i * 11;
    const tone = toneOf(i, { filled, ghost, color });
    for (let row = 0; row < 6; row++) {
      pixels.run(left + 2 - (row >> 1), y + row, 8, tone);
    }

    for (let row = 1; row < 5 && i >= filled && i < ghost; row++) {
      pixels.run(left + 3 - (row >> 1), y + row, 6, PAINT.wine);
    }
  }
}

export function drawMeter(pixels, { x, y, width, height = 4, share, color, back = PAINT.navy }) {
  pixels.box([x - 1, y - 1, width + 2, height + 2], PAINT.ink);
  pixels.box([x, y, width, height], back);
  pixels.box([x, y, Math.ceil(width * Math.max(0, Math.min(1, share))), height], color);
}

export function drawKeycap(pixels, { x, y, width, isDown = false }) {
  const drop = isDown ? 1 : 0;
  pixels.box([x + 1, y + 2, width - 2, 9], PAINT.ink);
  pixels.box([x, y + drop + 1, width, 7], PAINT.mist);
  pixels.box([x + 1, y + drop, width - 2, 9], PAINT.mist);
}
