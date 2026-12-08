import { describe, expect, it } from 'vitest';
import { drawWaterStrip } from '../../../../src/render/scene/ambient/water-strip.js';

const recorder = () => {
  const rects = [];
  const painter = {
    rects,
    use: () => painter,
    alpha: () => painter,
    rect: (...args) => rects.push(args) && painter,
  };

  return painter;
};

const colors = { cisternWater: ['deep', 'under', 'line', 'glint'] };
const WATER = { from: 0, to: 100, surface: 180, depth: 12 };

function rectsOf(effect, game = null) {
  const painter = recorder();
  drawWaterStrip(painter, { effect, tick: 0, cameraX: 0, colors, game });

  return painter.rects;
}

describe('still water over a stretch of its zone', () => {
  it('lays its deep body under the surface line, as wide as the stretch on screen', () => {
    expect(rectsOf(WATER)[0]).toEqual([0, 182, 100, 10]);
  });

  it('draws nothing when its stretch is off the screen', () => {
    expect(rectsOf({ ...WATER, from: 500, to: 600 })).toEqual([]);
  });

  it('rings whoever stands in it', () => {
    const game = { fighters: [{ state: 'idle', x: 50 }], camera: { x: 0 } };

    expect(rectsOf(WATER, game).length - rectsOf(WATER).length).toBe(6);
  });
});
