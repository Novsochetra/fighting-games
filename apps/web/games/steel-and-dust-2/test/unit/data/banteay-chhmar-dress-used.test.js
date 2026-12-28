import { describe, expect, it } from 'vitest';
import { BANTEAY_CHHMAR } from '../../../src/data/backdrops/banteay-chhmar.js';
import { BANTEAY_CHHMAR as MISSION } from '../../../src/data/missions/specs/27-banteay-chhmar.js';

function wordsOf(value) {
  if (typeof value === 'string') {
    return [value];
  }

  return value && typeof value === 'object' ? Object.values(value).flatMap(wordsOf) : [];
}

const { dress, ...backdrop } = BANTEAY_CHHMAR;
const named = new Set([MISSION, backdrop].flatMap(wordsOf));

describe('the dressing of Banteay Chhmar', () => {
  // the road loads every piece of the table before it starts
  it('is all used: set by a zone, or played by the air or the water', () => {
    const unused = Object.entries(dress).filter(
      ([name, { frames = [] }]) => ![name, ...frames].some((word) => named.has(word)),
    );

    expect(unused.map(([name]) => name)).toEqual([]);
  });
});
