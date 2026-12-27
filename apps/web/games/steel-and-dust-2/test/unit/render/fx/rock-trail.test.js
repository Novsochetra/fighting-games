import { describe, expect, it } from 'vitest';
import { drawRockTrail } from '../../../../src/render/fx/rock-trail.js';
import { pictureRecorder } from '../../../support/picture-recorder.js';

const STONE = { x: 200, y: 100, vy: -2, speed: 1.7, direction: 1 };

function grainsAt(time) {
  const { painter, rects } = pictureRecorder();
  drawRockTrail(painter, { ...STONE, time });

  return rects;
}

describe('the grit a thrown stone loses', () => {
  it('begins once it has flown a little, and stays a few single grains', () => {
    expect(grainsAt(0)).toEqual([]);
    expect(grainsAt(40).length).toBeGreaterThan(3);
    expect(grainsAt(40).every(({ width, height }) => width === 1 && height === 1)).toBe(true);
    expect(grainsAt(400).length).toBeLessThan(10);
  });

  it('hangs behind it, whichever way it flies', () => {
    const behind = grainsAt(60).map(({ x }) => x - STONE.x);
    const { painter, rects } = pictureRecorder();
    drawRockTrail(painter, { ...STONE, direction: -1, time: 60 });

    expect(Math.max(...behind)).toBeLessThan(2);
    expect(Math.min(...rects.map(({ x }) => x - STONE.x))).toBeGreaterThan(-2);
  });
});
