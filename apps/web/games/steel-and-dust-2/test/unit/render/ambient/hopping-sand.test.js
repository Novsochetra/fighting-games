import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../../src/config.js';
import { drawAmbientEffect } from '../../../../src/render/scene/ambient/index.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';

const effect = {
  ...{ kind: 'sandDrift', hops: true, plane: 'front', count: 26, drift: 1, wind: -1 },
  walk: GROUND_Y,
};
const FLAT = { heights: null, platforms: [], water: [] };
const EDGE = 200;
const STEP = {
  ...FLAT,
  heights: Array.from({ length: 500 }, (_, x) => GROUND_Y - (x < EDGE ? 16 : 0)),
};

function grainsOver(ticks, terrain = FLAT) {
  const { painter, rects } = pictureRecorder();
  const colors = { sandDrift: ['#aaaaaa', '#bbbbbb'] };
  for (let tick = 0; tick < ticks; tick += 3) {
    drawAmbientEffect(painter, { effect, tick, cameraX: 0, colors, game: { terrain } });
  }

  return rects;
}

describe('sand that hops along a road', () => {
  it('is single grains just over the floor, never see-through', () => {
    const grains = grainsOver(900);

    expect(grains.length).toBeGreaterThan(900);
    expect(grains.every(({ alpha, height, width }) => alpha === 1 && height * width <= 2)).toBe(
      true,
    );
    expect(grains.every(({ y }) => y < GROUND_Y && y > GROUND_Y - 10)).toBe(true);
  });

  // Bug: its streaks slid over the brick face of a step as see-through bars.
  it('keeps to the floor of its own column, off the face of a step', () => {
    const grains = grainsOver(900, STEP);
    const above = grains.filter(({ x }) => x < EDGE);

    expect(above.length).toBeGreaterThan(100);
    expect(above.every(({ y }) => y < GROUND_Y - 16)).toBe(true);
    expect(grains.some(({ x }) => Math.abs(x - EDGE) < 3)).toBe(false);
  });

  it('is not on water', () => {
    const wet = { ...FLAT, water: [{ from: -50, to: 500, level: GROUND_Y }] };

    expect(grainsOver(300, wet)).toEqual([]);
  });
});
