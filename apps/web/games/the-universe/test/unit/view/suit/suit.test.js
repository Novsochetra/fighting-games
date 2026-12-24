import { describe, expect, it } from 'vitest';
import { FINISH } from '../../../../src/view/sculpt/clay.js';
import { PARTS } from '../../../../src/view/suit/joints.js';
import { readySuit, sculptSuit, suitGeometry } from '../../../../src/view/suit/suit.js';

const MOST_TRIANGLES = 30000;

const mesh = sculptSuit();
const points = Array.from({ length: mesh.n }, (_, i) => mesh.pos.slice(i * 3, i * 3 + 3));
const tags = Array.from({ length: mesh.n }, (_, i) => mesh.ext.slice(i * 4, i * 4 + 4));
const reach = (axis) => {
  const values = points.map((point) => point[axis]);

  return [Math.min(...values), Math.max(...values)];
};

describe('the suit', () => {
  it('stays light enough to draw twice a frame, once for its shadow', () => {
    expect(mesh.idx.length / 3).toBeLessThan(MOST_TRIANGLES);
  });

  it('is whole: every number is one, and every normal is 1 long', () => {
    expect([...mesh.pos, ...mesh.nor, ...mesh.col].every(Number.isFinite)).toBe(true);

    for (let i = 0; i < mesh.nor.length; i += 3) {
      expect(Math.hypot(...mesh.nor.slice(i, i + 3))).toBeCloseTo(1, 3);
    }
  });

  it('stands on the ground, as tall as the camera and the lamp take it to be', () => {
    const [soles, crest] = reach(1);

    expect(soles).toBeCloseTo(0, 1);
    expect(crest).toBeGreaterThan(1.9);
    expect(crest).toBeLessThan(2);
  });

  it('is as wide on its left as on its right', () => {
    const [right, left] = reach(0);

    expect(left).toBeCloseTo(-right, 3);
  });

  it('has each part that moves and each finish', () => {
    expect(new Set(tags.map(([part]) => part))).toEqual(new Set(Object.values(PARTS)));
    expect(new Set(tags.map((tag) => tag[3]))).toEqual(new Set(Object.values(FINISH)));
  });

  it('bends its boots with the shin and never its body', () => {
    const boots = tags.filter(([part], i) => part === PARTS.leg && points[i][1] < 0.25);
    const body = tags.filter(([part]) => part === PARTS.body);

    expect(boots.every(([, , bend]) => bend === 1)).toBe(true);
    expect(body.every(([, , bend]) => bend === 0)).toBe(true);
  });

  it('is sculpted once, and each astronaut gets a copy to throw away', () => {
    expect(readySuit()).toBe(readySuit());
    expect(suitGeometry()).not.toBe(readySuit());
  });
});
