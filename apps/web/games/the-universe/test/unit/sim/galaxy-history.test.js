import { describe, expect, it } from 'vitest';
import { galaxyAt, historyOf, SHAPE } from '../../../src/sim/galaxy-history.js';
import { eventsOf } from '../../../src/sim/galaxy-words.js';
import { galaxiesAround, galaxyByKey, homeStar } from '../../../src/sim/galaxy.js';
import { DEFAULTS } from '../../../src/sim/universe.js';

const home = () => galaxyByKey(DEFAULTS, homeStar(DEFAULTS).g);
const near = () => galaxiesAround(DEFAULTS, home(), 4);

describe('the life of a galaxy', () => {
  it('gathers from gas, then settles into its shape', () => {
    const galaxy = home();
    const { born, settles } = historyOf(galaxy);

    expect(galaxyAt(galaxy, born - 1).exists).toBe(false);
    expect(galaxyAt(galaxy, born - 1).light).toBe(0);
    expect(galaxyAt(galaxy, born + 100).order).toBeLessThan(0.5);
    expect(galaxyAt(galaxy, born + settles).order).toBe(1);
  });

  it('has the first star’s galaxy in full shape before that star has planets', () => {
    const { born, settles } = historyOf(home());

    expect(born + settles).toBeLessThan(1000);
  });

  it('reads the same at any moment, whatever was looked at before', () => {
    const galaxy = home();
    const once = galaxyAt(galaxy, 9000);
    galaxyAt(galaxy, 15000);

    expect(galaxyAt(galaxy, 9000)).toEqual(once);
  });

  it('runs low on gas, so it makes fewer and fewer stars', () => {
    const galaxy = home();
    const young = galaxyAt(galaxy, 1500);
    const old = galaxyAt(galaxy, 60000);

    expect(young.newStars).toBeGreaterThan(old.newStars * 10);
    expect(old.stars).toBeGreaterThan(young.stars);
  });
});

describe('two galaxies that crash', () => {
  it('brings the other one closer, then leaves one galaxy of a new shape', () => {
    const galaxy = home();
    const { crash } = historyOf(galaxy);
    const far = galaxyAt(galaxy, crash.time - 1200);
    const close = galaxyAt(galaxy, crash.time - 20);
    const after = galaxyAt(galaxy, crash.time);

    expect(far.guest.away).toBeGreaterThan(close.guest.away);
    expect(close.type).not.toBe(crash.leaves);
    expect(after.guest).toBeNull();
    expect(after.type).toBe(crash.leaves);
    expect(after.stars).toBeGreaterThan(close.stars);
  });

  it('lights the black hole in the core for a while', () => {
    const galaxy = home();
    const { crash } = historyOf(galaxy);

    expect(galaxyAt(galaxy, crash.time + 100).quasar).toBeGreaterThan(0.8);
    expect(galaxyAt(galaxy, crash.time + 9000).quasar).toBe(0);
  });

  it('is what every round and every ring galaxy comes from', () => {
    const made = near().filter(({ type }) => type === SHAPE.round || type === SHAPE.ring);

    expect(made.length).toBeGreaterThan(0);
    made.forEach((galaxy) => {
      const { crash } = historyOf(galaxy);

      expect(galaxyAt(galaxy, crash.time - 1).type).toBe(SHAPE.spiral);
      expect(galaxyAt(galaxy, crash.time).type).toBe(galaxy.type);
    });
  });
});

describe('the galaxies all around', () => {
  it('do not all share one life', () => {
    const lives = near().map((galaxy) => JSON.stringify(eventsOf(galaxy).map((event) => event.t)));

    expect(new Set(lives).size).toBe(lives.length);
  });

  it('have their events told in order', () => {
    near().forEach((galaxy) => {
      const times = eventsOf(galaxy).map((event) => event.t);

      expect(times).toEqual(times.toSorted((one, other) => one - other));
    });
  });

  it('are being born while the intro shows them', () => {
    const count = (now) => near().filter((galaxy) => galaxyAt(galaxy, now).exists).length;

    expect(count(340)).toBe(0);
    expect(count(600)).toBeGreaterThan(count(420));
    expect(count(600)).toBeGreaterThan(20);
  });
});
