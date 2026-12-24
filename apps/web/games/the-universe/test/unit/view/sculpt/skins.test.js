import { describe, expect, it } from 'vitest';
import { limbSkin, raised, spotOn } from '../../../../src/view/sculpt/skins.js';

const barrel = limbSkin([
  { y: 0, wide: 0.2, front: 0.1, back: 0.3 },
  { y: 1, wide: 0.2, front: 0.1, back: 0.3 },
]);

const near = (point) => point.map((value) => expect.closeTo(value, 4));

describe('a skin', () => {
  it.each([
    ['front', 0, [0, 0.5, 0.1]],
    ['left', 0.25, [0.2, 0.5, 0]],
    ['back', 0.5, [0, 0.5, -0.3]],
    ['right', 0.75, [-0.2, 0.5, 0]],
  ])('has its %s where it is asked for', (_, turn, point) => {
    expect(barrel.at(turn, 0.5)).toEqual(near(point));
  });

  it('faces away from its core all round', () => {
    for (const turn of [0, 0.2, 0.4, 0.6, 0.8]) {
      const { at, out } = spotOn(barrel, turn, 0.5);

      expect(at[0] * out[0] + at[2] * out[2]).toBeGreaterThan(0);
      expect(Math.hypot(...out)).toBeCloseTo(1);
    }
  });

  it('stays within its first and last ring', () => {
    expect(barrel.at(0, 2)).toEqual(near([0, 2, 0.1]));
    expect(barrel.at(0, -1)).toEqual(near([0, -1, 0.1]));
  });

  it('reads the same with its rings from the top down', () => {
    const rings = [
      { y: 0, wide: 0.1 },
      { y: 0.5, wide: 0.3 },
      { y: 1, wide: 0.2 },
    ];
    const upward = limbSkin(rings).at(0.1, 0.7);

    expect(limbSkin([...rings].reverse()).at(0.1, 0.7)).toEqual(near(upward));
  });

  it('lifts a spot straight off it', () => {
    expect(raised(spotOn(barrel, 0, 0.5), 0.05).at).toEqual(near([0, 0.5, 0.15]));
  });
});
