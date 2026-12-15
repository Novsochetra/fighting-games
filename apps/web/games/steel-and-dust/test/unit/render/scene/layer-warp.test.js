import { describe, expect, it } from 'vitest';
import { drawLayerPicture } from '../../../../src/render/scene/layer-warp.js';

const image = { width: 100, height: 40 };

function drawsOf(layer, tick) {
  const draws = [];
  const context = { drawImage: (...args) => draws.push(args) };

  drawLayerPicture(context, { image, ...layer }, { x: 10, y: 5, tick });

  return draws;
}

const rowsAt = (draws) => draws.filter((draw) => draw.length === 9);

describe('a layer that moves within itself', () => {
  it('is drawn whole and still when it asks for nothing', () => {
    expect(drawsOf({}, 0)).toEqual([[image, 10, 5]]);
  });

  it("holds a smoke column's foot on its fire while its top leans and sways", () => {
    const plume = { foot: 30, lean: 6, sway: 2, period: 120 };
    const shiftOf = (tick, row) =>
      rowsAt(drawsOf({ plume }, tick)).find((draw) => draw[2] === row)[5] - 10;

    expect(shiftOf(0, 30)).toBe(0);
    expect(shiftOf(0, 0)).toBeLessThan(0);
    expect(shiftOf(0, 0)).not.toBe(shiftOf(30, 0));
  });

  it("shimmers only a water layer's rows under its top, a pixel each way", () => {
    const ripple = { top: 20, amount: 1, period: 60 };
    const draws = rowsAt(drawsOf({ ripple }, 7));
    const above = draws.find((draw) => draw[2] === 0);
    const shifts = draws.filter((draw) => draw[2] >= 20).map((draw) => draw[5] - 10);

    expect(above[5]).toBe(10);
    expect(Math.max(...shifts.map(Math.abs))).toBe(1);
    expect(new Set(shifts).size).toBeGreaterThan(1);
  });
});
