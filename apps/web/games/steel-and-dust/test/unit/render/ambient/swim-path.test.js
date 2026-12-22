import { describe, expect, it } from 'vitest';
import { followerOf, swimAt } from '../../../../src/render/scene/ambient/swim-path.js';

const duck = { from: 100, to: 200, speed: 0.5, rest: 40, paces: true };
const snake = { from: 300, to: 100, speed: 1, every: 500, fade: 10 };

describe('a swimmer that paces between two spots', () => {
  it('swims there, rests, and swims back the other way', () => {
    expect(swimAt(duck, 100)).toMatchObject({ x: 150, direction: 1, moves: true });
    expect(swimAt(duck, 220)).toMatchObject({ x: 200, moves: false });
    expect(swimAt(duck, 340)).toMatchObject({ x: 150, direction: -1, moves: true });
    expect(swimAt(duck, 460)).toMatchObject({ x: 100, moves: false });
  });

  it('never leaves its stretch or jumps along it', () => {
    const xs = Array.from({ length: 960 }, (_, tick) => swimAt(duck, tick).x);
    const steps = xs.slice(1).map((x, i) => Math.abs(x - xs[i]));

    expect(Math.min(...xs)).toBe(100);
    expect(Math.max(...xs)).toBe(200);
    expect(Math.max(...steps)).toBeLessThanOrEqual(0.5);
  });
});

describe('a swimmer that crosses', () => {
  it('fades in and out at its ends and is away between its crossings', () => {
    expect(swimAt(snake, 5)).toMatchObject({ x: 295, direction: -1, shown: 0.5 });
    expect(swimAt(snake, 100).shown).toBe(1);
    expect(swimAt(snake, 300)).toBeNull();
    expect(swimAt(snake, 600)).toMatchObject({ x: 200 });
  });

  it('starts again at once without a time of its own', () => {
    expect(swimAt({ ...snake, every: undefined }, 250).x).toBe(250);
  });
});

describe('one that follows another', () => {
  it('keeps behind it and is never swum over at the ends, where it waits its turn', () => {
    const duckling = followerOf(duck, { behind: 12, frames: ['duckling'] });

    for (let tick = 0; tick < 960; tick += 7) {
      const [lead, after] = [swimAt(duck, tick), swimAt(duckling, tick)];
      const isPassing = lead.direction !== after.direction || !after.moves;

      expect(after.x).toBeGreaterThanOrEqual(112);
      expect(after.x).toBeLessThanOrEqual(188);
      expect(isPassing || Math.abs(Math.abs(lead.x - after.x) - 12) < 1e-6).toBe(true);
    }
  });

  it('crosses so many px after its leader', () => {
    const second = followerOf(snake, { behind: 20 });

    expect(swimAt(second, 100).x - swimAt(snake, 100).x).toBeCloseTo(20);
  });
});
