import { describe, expect, it } from 'vitest';
import { Universe } from '../../src/sim/universe.js';

const LIVING = 2600;
const EARLIER = 1700;

function historyOf(universe) {
  return JSON.stringify({
    t: universe.t,
    events: universe.events,
    planets: universe.planets.map((planet) => [
      planet.name,
      planet.T,
      planet.water,
      planet.stage,
      [...planet.life.species.values()].map(({ id, name, born, died }) => [id, name, born, died]),
    ]),
  });
}

function universeAt(time, changes = []) {
  const universe = new Universe({ seed: 'phnom-penh' }, changes);
  universe.goto(time);

  return universe;
}

const asteroidOn = (planet) => ({ id: 1, t: EARLIER + 50, planet, act: 'asteroid', value: 1 });

describe('the history of a universe', () => {
  it('is the same each time for one seed, and life begins in it', () => {
    const first = universeAt(LIVING);

    expect(historyOf(universeAt(LIVING))).toBe(historyOf(first));
    expect(first.planets.some((planet) => planet.life.species.size > 0)).toBe(true);
  });

  it('comes out the same after going back in time and on again', () => {
    const universe = universeAt(LIVING);
    const before = historyOf(universe);

    universe.goto(EARLIER);
    expect(universe.t).toBe(EARLIER);

    universe.goto(LIVING);
    expect(historyOf(universe)).toBe(before);
  });

  it('changes with an asteroid, and is as it was once that is undone', () => {
    const universe = universeAt(LIVING);
    const before = historyOf(universe);
    const living = universe.planets.findIndex((planet) => planet.life.species.size > 0);

    universe.setChanges([asteroidOn(living)], EARLIER);
    universe.goto(LIVING);
    expect(historyOf(universe)).not.toBe(before);

    universe.setChanges([], EARLIER);
    universe.goto(LIVING);
    expect(historyOf(universe)).toBe(before);
  });

  it('goes on after the star has died', () => {
    const universe = new Universe({ seed: 'phnom-penh', kind: 'giant', starMass: 2.4, planets: 2 });
    const after = universe.end + 100;

    expect(universe.goto(after)).toBe(true);
    expect(universe.t).toBe(after);
  });
});
