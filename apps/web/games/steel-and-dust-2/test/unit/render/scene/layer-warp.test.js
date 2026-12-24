import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { drawLayerPicture } from '../../../../src/render/scene/layer-warp.js';

const image = { width: 100, height: 40 };

function drawsOf(layer, tick, turn, x = 10) {
  const draws = [];
  const context = { drawImage: (...args) => draws.push(args) };

  drawLayerPicture(context, { image, ...layer }, { x, y: 5, tick, turn });

  return draws;
}

const rowsAt = (draws) => draws.filter((draw) => draw.length === 9);

describe('a layer that moves within itself', () => {
  it('is drawn whole and still when it asks for nothing', () => {
    expect(drawsOf({}, 0)).toEqual([[image, 10, 5]]);
  });

  it('lays only the painted part of its picture', () => {
    const box = [20, 8, 30, 12];

    expect(drawsOf({ box }, 0)).toEqual([[image, 20, 8, 30, 12, 30, 13, 30, 12]]);
    expect(drawsOf({ box: [0, 0, 0, 0] }, 0)).toEqual([]);
  });

  it('is not laid while its painted part is well off the screen', () => {
    const box = [0, 0, 30, 40];

    expect(drawsOf({ box }, 0, 0, VIEW_WIDTH + 200)).toEqual([]);
    expect(drawsOf({ box }, 0, 0, -200)).toEqual([]);
    expect(drawsOf({ box }, 0, 0, -20)).toHaveLength(1);
  });

  it('lays neighbouring strips that sway alike as one, with no row left out', () => {
    const hang = { from: 4, to: 40, amount: 2, period: 200 };
    const strips = rowsAt(drawsOf({ hang }, 75)).filter((draw) => draw[2] >= 4);

    expect(strips.length).toBeLessThanOrEqual(3);
    expect(strips.reduce((rows, draw) => rows + draw[4], 0)).toBe(36);
  });

  it("shows only down to its shore's water while it comes up from behind it", () => {
    const until = 30;

    expect(drawsOf({ until }, 0)).toEqual([[image, 0, 0, 100, 25, 10, 5, 100, 25]]);
    expect(drawsOf({ until: 200 }, 0)).toEqual([[image, 0, 0, 100, 40, 10, 5, 100, 40]]);
    expect(drawsOf({ until: 4 }, 0)).toEqual([]);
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

  it('holds hanging roots where they grow and swings them further the lower they hang', () => {
    const hang = { from: 4, to: 40, amount: 6, period: 200 };
    const shifts = (tick) =>
      rowsAt(drawsOf({ hang }, tick))
        .filter((draw) => draw[2] >= 4)
        .map((draw) => draw[5] - 10);
    const swung = shifts(75);

    expect(swung[0]).toBe(0);
    expect(swung.at(-1)).toBeGreaterThanOrEqual(3);
    expect(swung).toEqual([...swung].sort((first, second) => first - second));
    expect(shifts(175).at(-1)).toBeLessThanOrEqual(-3);
  });

  it('shakes what hangs harder and faster once its boss has turned', () => {
    const hang = { from: 4, to: 40, amount: 2, period: 400, turned: { amount: 8, period: 80 } };
    const reach = (turn) =>
      Math.max(
        ...Array.from({ length: 80 }, (_, tick) =>
          Math.abs(rowsAt(drawsOf({ hang }, tick, turn)).at(-1)[5] - 10),
        ),
      );

    expect(reach(undefined)).toBe(reach(0));
    expect(reach(0.5)).toBeGreaterThan(reach(0));
    expect(reach(1)).toBeGreaterThan(reach(0.5));
  });
});
