import { describe, expect, it } from 'vitest';
import { aheadOf } from '../../../../src/hud/inspect/ahead.js';
import { starTarget } from '../../../../src/hud/inspect/targets.js';

const star = { kind: 'sun', mass: 1, born: 1000, x: 0, y: 0, z: 0 };
const HOME = { ...star, id: 'home', name: 'Ellon' };
const LEFT = { ...star, id: 'left', name: 'Lunis' };
const RIGHT = { ...star, id: 'right', name: 'Vera' };
const FORMING = { ...star, id: 'forming', name: 'Julon', born: 3100 };
const BEHIND = { ...star, id: 'behind', name: 'Xesk' };

const seenAt = (x) => ({ x, y: 400, d: 5 });

function uiIn({ places, picked = null, discs }) {
  const stars = [LEFT, RIGHT, FORMING, BEHIND];

  return {
    off: 0,
    discs,
    s: { star: HOME },
    inspector: { isOpen: Boolean(picked), target: picked },
    g: {
      mode: 'ship',
      T: 3000,
      lowness: 0,
      planets: [],
      sun: { size: 20 },
      cam: { fov: 90 },
      size: { w: 1000, h: 800 },
      chart: { center: { clone: () => ({ set: () => ({}) }) } },
      screen: () => seenAt(500),
      voyage: {
        ratio: 0.5,
        around: () => stars.map((near) => ({ q: near })),
        see: ({ id }) => places[id] ?? null,
        away: () => 8,
      },
    },
  };
}

const nameAhead = (view, before) => aheadOf(uiIn(view), before)?.name;

describe('what the ship points at', () => {
  it('is the star nearest to the middle, never the one it is at', () => {
    expect(nameAhead({ places: { left: seenAt(440), right: seenAt(700) } })).toBe('Lunis');
  });

  it('stays the same until another is clearly nearer', () => {
    const places = { left: seenAt(440), right: seenAt(550) };

    expect(nameAhead({ places }, starTarget(LEFT))).toBe('Lunis');
    expect(nameAhead({ places: { ...places, right: seenAt(505) } }, starTarget(LEFT))).toBe('Vera');
  });

  it('is a shining star before one that still forms', () => {
    expect(nameAhead({ places: { forming: seenAt(500), right: seenAt(620) } })).toBe('Vera');
    expect(nameAhead({ places: { forming: seenAt(500) } })).toBe('Julon');
  });

  it('is never a star hidden behind a planet or the sun', () => {
    const places = { left: seenAt(500), right: seenAt(800) };

    expect(nameAhead({ places, discs: [[480, 380, 200]] })).toBe('Vera');
  });

  it('is the star the player picked, wherever it is', () => {
    const picked = starTarget(BEHIND);

    expect(nameAhead({ places: { left: seenAt(500) }, picked })).toBe('Xesk');
  });

  it('is nothing with an empty view', () => {
    expect(aheadOf(uiIn({ places: { left: seenAt(1200) } }))).toBeNull();
  });
});
