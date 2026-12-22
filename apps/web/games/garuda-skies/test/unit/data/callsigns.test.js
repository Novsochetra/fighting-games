import { describe, expect, it } from 'vitest';
import { makeCallsign } from '../../../src/data/callsigns.js';

// The live service's rule for a name, which every callsign the game makes up must pass.
const PASSES = /^[A-Za-z]+ [A-Za-z]+$/;
const REFUSED = /(www|http|\.com|admin|moderator|\bmod\b|staff|official)/i;
const WORDS_EACH = 12;

const nameAt = (first, second) => {
  const picks = [first, second];

  return makeCallsign(() => (picks.shift() + 0.5) / WORDS_EACH);
};

const all = Array.from({ length: WORDS_EACH * WORDS_EACH }, (_, i) =>
  nameAt(Math.floor(i / WORDS_EACH), i % WORDS_EACH),
);

describe('callsigns', () => {
  it('are two words from the game’s own lists, never typed ones', () => {
    expect(new Set(all).size).toBe(WORDS_EACH * WORDS_EACH);
    expect(all.filter((name) => !PASSES.test(name))).toEqual([]);
  });

  it('are all names the live service lets fly', () => {
    const refused = all.filter((name) => name.length > 16 || REFUSED.test(name));

    expect(refused).toEqual([]);
  });

  it('takes its words from anywhere in both lists', () => {
    expect([makeCallsign(() => 0), makeCallsign(() => 0.999)]).toEqual([
      'Red Tiger',
      'Night Eagle',
    ]);
  });
});
