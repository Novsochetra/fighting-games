import { describe, expect, it } from 'vitest';
import { galaxyAt, historyOf } from '../../../src/sim/galaxy-history.js';
import { describeGalaxy, eventsBetween } from '../../../src/sim/galaxy-words.js';
import { galaxyByKey, homeStar } from '../../../src/sim/galaxy.js';
import { DEFAULTS } from '../../../src/sim/universe.js';

const home = galaxyByKey(DEFAULTS, homeStar(DEFAULTS).g);
const { born, crash } = historyOf(home);
const wordsAt = (now) => describeGalaxy(galaxyAt(home, now));

describe('what is said of a galaxy', () => {
  it('follows its life', () => {
    expect(wordsAt(born - 10)).toContain('Only gas so far');
    expect(wordsAt(born + 80)).toContain('Young and ragged');
    expect(wordsAt(1500)).toContain('Full of newborn stars');
    expect(wordsAt(60000)).toContain('Old and red');
    expect(wordsAt(60000)).toContain('almost no new stars');
  });

  it('warns of a crash by name, then tells of the core it lights', () => {
    expect(wordsAt(crash.time - 100)).toContain(`${crash.guest} galaxy is falling toward it`);
    expect(wordsAt(crash.time + 80)).toContain('Two galaxies becoming one');
    expect(wordsAt(crash.time + 80)).toContain('a burning quasar core');
  });
});

describe('the events of a galaxy between two moments', () => {
  it('has each one once, as time passes it', () => {
    const texts = (from, to) => eventsBetween(home, from, to).map(({ text }) => text);

    expect(texts(crash.time - 1, crash.time)).toEqual([`It crashes into ${crash.guest} galaxy`]);
    expect(texts(crash.time, crash.time + 1)).toEqual([]);
  });
});
