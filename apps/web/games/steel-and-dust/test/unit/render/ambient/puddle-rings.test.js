import { describe, expect, it } from 'vitest';
import { drawPuddleRings } from '../../../../src/render/scene/ambient/puddle-rings.js';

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

describe('rings on a puddle', () => {
  it('rings a puddle now and then', () => {
    const painter = recorder();
    const effect = { spots: [{ x: 40, y: 179 }] };
    const colors = { glints: ['a', 'b', 'c'] };
    const ticks = Array.from({ length: 70 }, (_, tick) => tick);
    ticks.forEach((tick) => drawPuddleRings(painter, { effect, tick, cameraX: 0, colors }));

    expect(painter.rects.length).toBeGreaterThan(0);
  });
});
