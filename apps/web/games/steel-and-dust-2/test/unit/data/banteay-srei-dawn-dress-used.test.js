import { describe, expect, it } from 'vitest';
import { BANTEAY_SREI_DAWN } from '../../../src/data/backdrops/banteay-srei-dawn.js';
import { BANTEAY_SREI_DAWN as MISSION } from '../../../src/data/missions/specs/28-banteay-srei-dawn.js';

function wordsOf(value) {
  if (typeof value === 'string') {
    return [value];
  }

  return value && typeof value === 'object' ? Object.values(value).flatMap(wordsOf) : [];
}

const { dress, decks, ...backdrop } = BANTEAY_SREI_DAWN;
const named = new Set([MISSION, backdrop].flatMap(wordsOf));

describe('the dressing of Banteay Srei at dawn', () => {
  // the road loads every piece of the table before it starts
  it('is all used: set by a zone, or played by the air or the water', () => {
    const unused = Object.entries(dress).filter(
      ([name, { frames = [] }]) => ![name, ...frames].some((word) => named.has(word)),
    );

    expect(unused.map(([name]) => name)).toEqual([]);
  });

  it('has no deck that no zone lays, the tipped looks of the slab apart', () => {
    const unused = Object.keys(decks).filter((name) => !named.has(name));

    expect(unused.filter((name) => !name.startsWith('sdPlatSlab96'))).toEqual([]);
  });
});
