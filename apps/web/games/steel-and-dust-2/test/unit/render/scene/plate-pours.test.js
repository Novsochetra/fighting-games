import { describe, expect, it } from 'vitest';
import { drawPours } from '../../../../src/render/scene/plate-pours.js';
import { createPixelCanvas } from '../../../support/pixel-canvas.js';

const FALL = [2, 3, 4, 6];
const ROWS = [3, 4, 5, 6, 7, 8];
const LONGEST = 240;

const shadeOf = (y) => (y * 20).toString(16).padStart(2, '0');

function stripedPlate() {
  const image = createPixelCanvas(8, 12);
  const context = image.getContext('2d');
  for (let y = 0; y < image.height; y++) {
    context.fillStyle = `#${shadeOf(y)}0000`;
    context.fillRect(0, y, image.width, 1);
  }

  return image;
}

function poured(plate, where = {}) {
  const screen = createPixelCanvas(20, 20);
  drawPours(screen.getContext('2d'), { image: stripedPlate(), ...plate }, { x: 0, ...where });

  return screen;
}

const redsOf = (screen, x, rows) => rows.map((y) => Math.round(screen.pixel(x, y)[0]));
const sorted = (values) => [...values].sort((one, other) => one - other);

describe("the water painted in a zone's far plate", () => {
  it('runs in its own strip for ever, every painted row there once and none left bare', () => {
    const painted = ROWS.map((y) => y * 20);
    const seen = new Set();
    for (let tick = 0; tick < LONGEST; tick++) {
      const reds = redsOf(poured({ pours: [FALL] }, { tick }), 3, ROWS);
      expect(sorted(reds)).toEqual(painted);
      seen.add(reds.join());
    }

    expect(seen.size).toBe(ROWS.length);
  });

  it('never leaves the strip, and goes where the plate goes', () => {
    const screen = poured({ pours: [FALL], offsetY: 2 }, { x: 5, tick: 7 });
    const covered = [];
    for (let y = 0; y < screen.height; y++) {
      for (let x = 0; x < screen.width; x++) {
        if (screen.pixel(x, y)[3] > 0) {
          covered.push([x, y]);
        }
      }
    }

    expect(covered).toHaveLength(FALL[2] * FALL[3]);
    expect(covered[0]).toEqual([7, 5]);
    expect(covered[covered.length - 1]).toEqual([10, 10]);
  });

  it('runs down, not up', () => {
    const shadeAt = (tick) => redsOf(poured({ pours: [FALL] }, { tick }), 3, ROWS);

    expect(shadeAt(2)[1]).toBe(shadeAt(0)[0]);
  });

  it('puts two strips side by side on different beats', () => {
    const pours = [
      [0, 3, 2, 5],
      [4, 3, 2, 5],
    ];
    const screen = poured({ pours }, { tick: 0 });
    const rows = ROWS.slice(0, 5);

    expect(redsOf(screen, 0, rows)).not.toEqual(redsOf(screen, 4, rows));
  });

  it('is nothing for a plate with no water in it', () => {
    expect(poured({}).data.every((value) => value === 0)).toBe(true);
  });
});
