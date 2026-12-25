import { describe, expect, it } from 'vitest';
import { PARTS, sculptCraft } from '../../../../src/view/craft/craft.js';
import { CORE, LEGS } from '../../../../src/view/craft/gear.js';
import { onWing } from '../../../../src/view/craft/hull-skins.js';

const MOST_TRIANGLES = 25000;

const mesh = sculptCraft();
const points = Array.from({ length: mesh.n }, (_, i) => mesh.pos.slice(i * 3, i * 3 + 3));
const pointsOf = (part) => points.filter((_, i) => mesh.ext[i * 4] === part);
const reach = (list, axis) => {
  const values = list.map((point) => point[axis]);

  return [Math.min(...values), Math.max(...values)];
};

describe('the ship', () => {
  it('stays light enough to draw twice a frame, once for its shadow', () => {
    expect(mesh.idx.length / 3).toBeLessThan(MOST_TRIANGLES);
  });

  it('is whole: every number is one, and every normal is 1 long', () => {
    expect([...mesh.pos, ...mesh.nor, ...mesh.col].every(Number.isFinite)).toBe(true);

    for (let i = 0; i < mesh.nor.length; i += 3) {
      expect(Math.hypot(...mesh.nor.slice(i, i + 3))).toBeCloseTo(1, 3);
    }
  });

  it('is as wide on its left as on its right, and wider than it is long', () => {
    const [right, left] = reach(pointsOf(PARTS.body), 0);
    const [tail, nose] = reach(pointsOf(PARTS.body), 2);

    expect(left).toBeCloseTo(-right, 3);
    expect(left - right).toBeGreaterThan(nose - tail);
  });

  it('stands on its gear alone', () => {
    const [soles] = reach(pointsOf(PARTS.gear), 1);
    const [belly] = reach(pointsOf(PARTS.body), 1);

    expect(soles).toBeCloseTo(0, 1);
    expect(belly).toBeGreaterThan(0.1);
  });

  // the wings once went away with the light ring as the gear came out
  it('keeps its wings when the gear is out and the light ring is away', () => {
    const [, span] = reach(pointsOf(PARTS.body), 0);
    const [low, high] = reach(pointsOf(PARTS.ring), 1);

    expect(span).toBeGreaterThan(7);
    expect((low + high) / 2).toBeCloseTo(CORE, 3);
  });

  it('has a foot under each leg', () => {
    for (const [x, along] of LEGS) {
      const foot = pointsOf(PARTS.gear).filter(([, y]) => y < 0.1);

      expect(foot.some((point) => Math.hypot(point[0] - x, point[2] - along) < 0.8)).toBe(true);
    }
  });
});

describe('a place on the wing', () => {
  it('goes from the trailing edge to the leading one, at the span it was given', () => {
    const [back, span] = onWing([-1, 4]);
    const [front] = onWing([1, 4]);

    expect(span).toBe(4);
    expect(front).toBeGreaterThan(back + 2);
  });
});
