import { describe, expect, it, vi } from 'vitest';
import { actionsFor, canFlyTo } from '../../../../src/hud/inspect/actions.js';
import { galaxyTarget, planetTarget, starTarget } from '../../../../src/hud/inspect/targets.js';

const HOME = { id: 'home', name: 'Ellon', g: 'here', planets: 3 };
const AWAY = { id: 'away', name: 'Lunis', g: 'here', planets: 3 };
const ROCK = { i: 0, name: 'Orth', kind: 'rock', radius: 10 };
const GIANT = { i: 1, name: 'Ixdomir', kind: 'gas', radius: 40 };

function uiIn(game) {
  const calls = ['go', 'land', 'depart', 'sailTo', 'travelToGalaxy'].map((name) => [name, vi.fn()]);

  return {
    g: {
      planets: [ROCK, GIANT],
      focus: -1,
      travel: null,
      alt: 0,
      chart: { setLevel: vi.fn() },
      voyage: { isIn: ({ key }) => key === 'here' },
      ...game,
    },
    s: { star: HOME },
    ...Object.fromEntries(calls),
  };
}

const labelsOf = (ui, target) => actionsFor(ui, target).map(({ label }) => label);
const planetLabels = (game, planet) => labelsOf(uiIn(game), planetTarget(planet, HOME));

describe('what a planet offers', () => {
  it('is a flight to it from afar, and while still on the way', () => {
    expect(planetLabels({ mode: 'orbit' }, ROCK)).toEqual(['Fly there']);
    expect(planetLabels({ mode: 'orbit', focus: 0, travel: {} }, ROCK)).toEqual(['Fly there']);
    expect(planetLabels({ mode: 'ship', focus: 0, alt: 900 }, ROCK)).toEqual(['Fly there']);
  });

  it('is its ground once near, unless it has none', () => {
    expect(planetLabels({ mode: 'orbit', focus: 0 }, ROCK)).toEqual(['Land here']);
    expect(planetLabels({ mode: 'ship', focus: 0, alt: 12 }, ROCK)).toEqual(['Land here']);
    expect(planetLabels({ mode: 'orbit', focus: 1 }, GIANT)).toEqual(['See the whole system']);
  });

  it('runs what it says', () => {
    const far = uiIn({ mode: 'orbit' });
    actionsFor(far, planetTarget(GIANT, HOME))[0].run();
    expect(far.go).toHaveBeenCalledWith(1);

    const near = uiIn({ mode: 'orbit', focus: 0 });
    actionsFor(near, planetTarget(ROCK, HOME))[0].run();
    expect(near.land).toHaveBeenCalledOnce();
  });
});

describe('what a star offers', () => {
  it('is a trip on the map, and a flight from the ship', () => {
    const map = uiIn({ mode: 'map' });
    const ship = uiIn({ mode: 'ship' });

    expect(labelsOf(map, starTarget(AWAY))).toEqual(['Fly there']);
    expect(labelsOf(ship, starTarget(AWAY))).toEqual(['Fly there']);

    actionsFor(map, starTarget(AWAY))[0].run();
    actionsFor(ship, starTarget(AWAY))[0].run();
    expect(map.depart).toHaveBeenCalledWith(AWAY);
    expect(ship.sailTo).toHaveBeenCalledWith(AWAY);
  });

  it('is a zoom in where you are, and a flight back to the star you flew away from', () => {
    const parked = uiIn({ mode: 'map' });
    const adrift = uiIn({ mode: 'map', adrift: true });

    expect(labelsOf(parked, starTarget(HOME))).toEqual(['Go closer']);
    expect(labelsOf(adrift, starTarget({ ...HOME, id: 'ship' }))).toEqual(['Go closer']);
    expect(labelsOf(adrift, starTarget(HOME))).toEqual(['Fly there']);
  });

  it('is a flight to the home star only once the ship has left it', () => {
    const home = starTarget(HOME);

    expect(canFlyTo(uiIn({ mode: 'map' }), home)).toBe(false);
    expect(canFlyTo(uiIn({ mode: 'map', adrift: true }), home)).toBe(true);
    expect(canFlyTo(uiIn({ mode: 'deep' }), home)).toBe(true);
  });

  it('is a flight back to the star you left, from open space', () => {
    expect(labelsOf(uiIn({ mode: 'deep' }), starTarget(HOME))).toEqual(['Fly there']);
  });

  it('is the way back when you are at it', () => {
    const orbit = uiIn({ mode: 'orbit' });

    actionsFor(orbit, starTarget(HOME))[0].run();
    expect(orbit.go).toHaveBeenCalledWith(-1);
  });
});

describe('what a galaxy offers', () => {
  const here = galaxyTarget({ key: 'here', name: 'Sador' });
  const other = galaxyTarget({ key: 'other', name: 'Saria' });

  it('is a trip or its stars on the map, and a flight in open space', () => {
    expect(labelsOf(uiIn({ mode: 'map' }), other)).toEqual(['Fly there', 'See its stars']);
    expect(labelsOf(uiIn({ mode: 'map' }), here)).toEqual(['See its stars']);
    expect(labelsOf(uiIn({ mode: 'deep' }), other)).toEqual(['Fly there']);
  });
});
