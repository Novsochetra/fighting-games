import { describe, expect, it } from 'vitest';
import { bornWords } from '../../../src/hud/born-words.js';

const starNamed = (name) => ({ name, kind: 'sun', mass: 1 });
const born = (...names) => bornWords(names.map(starNamed));

describe('the message of stars being born', () => {
  it('names a single star and its kind', () => {
    expect(born('Julon')).toEqual({ text: 'Julon is born', small: 'Sun-like star' });
  });

  it('names a few stars, the newest first', () => {
    expect(born('Julon', 'Gador')).toEqual({ text: '2 stars are born', small: 'Gador, Julon' });
  });

  it('counts the stars it has no room to name', () => {
    expect(born('Julon', 'Gador', 'Zolix', 'Aeth', 'Bolis')).toEqual({
      text: '5 stars are born',
      small: 'Bolis, Aeth, Zolix and 2 more',
    });
  });
});
