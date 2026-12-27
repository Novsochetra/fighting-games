import { describe, expect, it } from 'vitest';
import { tongueAt } from '../../../../src/render/scene/ambient/storm-tongue.js';

const tongue = { from: 100, tornAt: 170 };
const at = (tick) => tongueAt(tongue, tick);

describe('the tongue of dust a boss comes in', () => {
  it('leans in from past the side, ever slower, and stands over the roof before it is torn', () => {
    const out = [100, 110, 125, 146, 169].map((tick) => at(tick).out);

    expect(out[0]).toBe(1);
    expect(out[1] - out[2]).toBeLessThan(out[0] - out[1] + 0.1);
    expect(out.slice(3)).toEqual([0, 0]);
  });

  it('is torn frame by frame once the beat comes, and is gone', () => {
    const torn = Array.from({ length: 40 }, (_, i) => at(170 + i));

    expect(torn.every(({ name, frame }, i) => name.endsWith('torn') && frame === i >> 2)).toBe(
      true,
    );
    expect(at(210)).toBeNull();
    expect(tongueAt(null, 170)).toBeNull();
  });
});
