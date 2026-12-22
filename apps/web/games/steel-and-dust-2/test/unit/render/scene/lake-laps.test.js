import { describe, expect, it } from 'vitest';
import { drawLaps, lapOf } from '../../../../src/render/scene/lake-laps.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';

const front = { ready: true, image: { name: 'front', width: 100, height: 20 } };
const ROWS = Array.from({ length: front.image.height }, (_, row) => row);

function lapsOver(span, { layer = front, cameraX = 0, tick = 0 } = {}) {
  const { painter, drawn } = pictureRecorder();
  drawLaps(painter.context, layer, span, { cameraX, y: 196, drift: 7.4, tick });

  return drawn;
}

describe("a swell that laps past its lake's banks", () => {
  it('runs in to lengths of its own, row by row, and slips a pixel or two with the swell', () => {
    const lengths = ROWS.map((row) => lapOf(row, 0));
    const slips = ROWS.map((row) => Math.abs(lapOf(row, 0) - lapOf(row, 60)));

    expect(new Set(lengths).size).toBeGreaterThan(5);
    expect(Math.min(...lengths)).toBeGreaterThanOrEqual(0);
    expect(Math.max(...slips)).toBeLessThanOrEqual(2);
  });

  it('is laid in whole rows at full strength, each against the bank it runs over', () => {
    const drawn = lapsOver({ from: 100, to: 300 });
    const rows = drawn.filter(({ x }) => x < 200);

    expect(drawn.every(({ alpha, rows: tall }) => alpha === 1 && tall === 1)).toBe(true);
    expect(rows.every(({ x, y }) => x >= 100 - lapOf(y - 196, 0))).toBe(true);
    expect(drawn.some(({ x }) => x === 300)).toBe(true);
  });

  it('draws nothing for a bank off the screen, nor before its picture is there', () => {
    expect(lapsOver({ from: -900, to: 900 })).toEqual([]);
    expect(lapsOver({ from: 100, to: 300 }, { layer: { ...front, ready: false } })).toEqual([]);
  });
});
