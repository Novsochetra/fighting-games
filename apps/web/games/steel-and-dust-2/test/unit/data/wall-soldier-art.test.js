import { describe, expect, it } from 'vitest';
import { lowestRow, readSheet } from '../../support/sheet-cells.js';

const SOLDIERS = ['stonespear', 'stoneshield', 'stonedrum'];
// struck off his feet he is in the air; the light round a carving glows out past it
const OFF_THE_GROUND = new Set(['ko', 'seam']);

function framesOf({ strips }) {
  return Object.entries(strips).flatMap(([strip, { frames }]) =>
    Array.from({ length: frames }, (_, frame) => ({ strip, frame })),
  );
}

function colorsOf({ width, height, alpha, rgb }) {
  const colors = new Set();
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      if (alpha(x, y) > 0) {
        colors.add(rgb(x, y).join());
      }
    }
  }

  return [...colors].map((color) => color.split(',').map(Number));
}

const touchesEdge = (image, { left, top, width, height }) => {
  for (let y = 0; y < height; y++) {
    if (image.alpha(left, top + y) > 0 || image.alpha(left + width - 1, top + y) > 0) {
      return true;
    }
  }

  return false;
};

describe.each(SOLDIERS)('the sheet of the %s', (kind) => {
  const { sprite, image, cellOf } = readSheet(kind);

  it('stands him on one ground line in every frame on his feet', () => {
    for (const { strip, frame } of framesOf(sprite)) {
      if (!OFF_THE_GROUND.has(strip)) {
        const row = lowestRow(image, cellOf(strip, frame));
        expect(Math.abs(row - sprite.feetY), `${strip} ${frame}: ${row}`).toBeLessThanOrEqual(2);
      }
    }
  });

  it('cuts no frame off at its side', () => {
    for (const { strip, frame } of framesOf(sprite)) {
      expect(touchesEdge(image, cellOf(strip, frame)), `${strip} ${frame}`).toBe(false);
    }
  });

  it('is drawn in at most 15 colours, none of them pink or purple', () => {
    const colors = colorsOf(image);

    expect(colors.length).toBeLessThanOrEqual(15);
    for (const [red, green, blue] of colors) {
      expect(blue > green + 12 && red > green + 12, `${red} ${green} ${blue}`).toBe(false);
    }
  });
});
