import { describe, expect, it } from 'vitest';
import { bubbleFrom, moveDrops, splashFrom } from '../../../src/motion/drops.js';

const UP = [0, 1, 0];
const middle = () => 0.5;

describe('drops and bubbles', () => {
  it('sends bubbles up, and ends them at the surface', () => {
    const below = [0, 990, 0];
    let bubbles = [bubbleFrom(below, UP, middle)];
    bubbles = moveDrops(bubbles, { up: UP, sea: 1000, dt: 0.5 });
    expect(bubbles[0].at[1]).toBeGreaterThan(990.5);

    const almostOut = [bubbleFrom([0, 999.9, 0], UP, middle)];
    expect(moveDrops(almostOut, { up: UP, sea: 1000, dt: 0.5 })).toEqual([]);
  });

  it('throws more water up from a harder splash, and lets it fall back', () => {
    const at = [0, 1000, 0];
    const soft = splashFrom(at, UP, 1, middle);
    const hard = splashFrom(at, UP, 6, middle);
    expect(hard.length).toBeGreaterThan(soft.length);

    const [drop] = moveDrops(soft, { up: UP, sea: 1000, dt: 0.4 });
    expect(drop.speed[1]).toBeLessThan(0);
  });

  it('forgets each drop as its life ends', () => {
    const drops = splashFrom([0, 1000, 0], UP, 2, middle);

    expect(moveDrops(drops, { up: UP, sea: 1000, dt: 5 })).toEqual([]);
  });
});
