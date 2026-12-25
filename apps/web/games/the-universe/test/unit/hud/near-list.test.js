import { describe, expect, it } from 'vitest';
import { nearList } from '../../../src/hud/near-list.js';

const star = { kind: 'sun', mass: 1, born: 1000, planets: 3 };
const near = (name, distance, more) => ({
  q: { ...star, id: name, name, ...more },
  d: distance,
});
const galaxy = (key, distance, more) => ({ key, name: key, type: 0, born: 300, distance, ...more });

const HERE = galaxy('Sador', 0);

const uiIn = ({ stars = [], galaxies = [], ...voyage }) => ({
  off: 0,
  g: {
    T: 3000,
    mode: 'deep',
    chart: { galaxies },
    voyage: {
      ratio: 0.5,
      gal: HERE,
      around: () => stars,
      farAway: ({ distance }) => distance,
      ...voyage,
    },
  },
});

describe('the list of what is near the ship', () => {
  it('puts the stars that shine before those that still form', () => {
    const rows = nearList(uiIn({ stars: [near('Julon', 1, { born: 3100 }), near('Vera', 4)] }));

    expect(rows.map(({ name, words }) => [name, words])).toEqual([
      ['Vera', '600 light years'],
      ['Julon', 'Still forming'],
    ]);
  });

  it('is short enough for one key a row', () => {
    const stars = Array.from({ length: 30 }, (_, i) => near(`Star ${i}`, i));

    expect(nearList(uiIn({ stars }))).toHaveLength(8);
  });

  it('is the galaxies that exist by now, once the ship is out of its own', () => {
    const galaxies = [
      galaxy('Orlon', 90),
      galaxy('Saria', 40),
      HERE,
      galaxy('Later', 1, { born: 9000 }),
    ];
    const rows = nearList(uiIn({ ratio: 2, galaxies }));

    expect(rows.map(({ key }) => key)).toEqual(['Sador', 'Saria', 'Orlon']);
  });
});
