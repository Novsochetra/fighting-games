import { describe, expect, it } from 'vitest';
import { withPortableMath } from '../../src/portable-math.js';

describe('portable math', () => {
  it('cuts what the chips round differently down to a float', () => {
    const exact = Math.sin(1);

    expect(withPortableMath(() => Math.sin(1))).toBe(Math.fround(exact));
  });

  it('hands back the result, and leaves Math as it was, even after an error', () => {
    const native = Math.sin;
    const fail = () => {
      throw new Error('stopped');
    };

    expect(withPortableMath(() => 'played')).toBe('played');
    expect(() => withPortableMath(fail)).toThrow('stopped');
    expect(Math.sin).toBe(native);
  });
});
