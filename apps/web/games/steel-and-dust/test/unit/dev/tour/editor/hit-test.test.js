import { describe, expect, it } from 'vitest';

import { nextPick, thingsAt } from '../../../../../dev/tour/src/editor/hit-test.js';

// a 4×4 picture whose left half shows and right half is clear
const HALF = {
  width: 4,
  height: 4,
  alpha: new Uint8ClampedArray(64).map((_, i) => (i % 16 < 8 && i % 4 === 3 ? 255 : 0)),
};
const maskOf = () => HALF;

const thing = (key, left, layer, masked = true) => ({
  key,
  layer,
  box: { left, top: 0, width: 4, height: 4 },
  mask: masked ? { image: {}, sx: 0, sy: 0 } : null,
});

describe('picking with the pointer', () => {
  it('picks what is drawn under the point, the one drawn last first', () => {
    const things = [thing('wall', 0, 0, false), thing('pot', 0, 3), thing('reed', 0, 3)];

    expect(thingsAt(things, { x: 1, y: 1 }, maskOf).map((found) => found.key)).toEqual([
      'reed',
      'pot',
      'wall',
    ]);
  });

  it('counts a click a couple of pixels off a thin thing, but not on its clear side far away', () => {
    const far = [thing('pot', 0, 3)];
    expect(thingsAt(far, { x: 3.5, y: 1 }, maskOf)).toHaveLength(1);
    expect(
      thingsAt(
        [{ ...far[0], box: { left: 0, top: 0, width: 8, height: 4 } }],
        { x: 7, y: 1 },
        () => ({ ...HALF, width: 8, alpha: new Uint8ClampedArray(128) }),
      ),
    ).toHaveLength(0);
  });

  it('reads a finer picture at the pixels it is drawn from', () => {
    const fine = { ...thing('stakes', 0, 3), box: { left: 0, top: 0, width: 40, height: 4 } };
    fine.mask.density = 2;
    const wide = { width: 80, height: 8, alpha: new Uint8ClampedArray(80 * 8 * 4) };
    for (let y = 0; y < 8; y++) {
      wide.alpha[(y * 80 + 60) * 4 + 3] = 255;
    }

    expect(thingsAt([fine], { x: 30, y: 1 }, () => wide)).toHaveLength(1);
    expect(thingsAt([fine], { x: 15, y: 1 }, () => wide)).toHaveLength(0);
  });

  it('goes round what is under the spot on clicks again', () => {
    const under = [thing('a', 0, 3), thing('b', 0, 2)];

    expect(nextPick(under, 'a').key).toBe('b');
    expect(nextPick(under, 'b').key).toBe('a');
  });
});
