import { describe, expect, it } from 'vitest';
import { standsOf } from '../../../../dev/scan/src/data/thing-stands.js';

const GROUND = 180;
const road = {
  terrain: { heights: new Array(400).fill(GROUND), platforms: [{ x: 200, y: 120, width: 40 }] },
  zone: {
    tiles: {
      blocks: [{ from: 100, to: 140, top: 90 }],
      backs: [{ from: 300, to: 360, top: 60, bottom: 150 }],
    },
  },
  water: [
    { x: 0, y: 190, width: 50, height: 26 },
    { x: 370, y: 160, width: 30, height: 56 },
  ],
};
const dress = (x, raise, on = 'ground') => standsOf.dress({ x, raise, on }, road, {});

describe('what a piece of dressing stands on', () => {
  it('is the ground when it is set down on it', () => {
    expect(dress(20, 0)).toBe('ground');
  });

  it('is the water when it is set down where the ground lies under it', () => {
    expect(dress(380, 0)).toBe('water');
  });

  it('is what the road has at the row it is lifted to', () => {
    expect(dress(210, GROUND - 120)).toBe('ground');
    expect(dress(120, GROUND - 90)).toBe('ground');
    expect(dress(320, GROUND - 100)).toBe('wall');
    expect(dress(20, -15)).toBe('water');
  });

  it('is not known where the road has nothing there', () => {
    expect(dress(250, 40)).toBeNull();
    expect(dress(250, 40, 'back')).toBeNull();
  });

  it('is nothing for what hangs or flies', () => {
    expect(dress(20, 0, 'hang')).toBe('hangs');
    expect(standsOf.dress({ x: 20, on: 'ground' }, road, { hover: true })).toBe('air');
  });
});

describe('what a deck stands on', () => {
  const sprites = { planks: { legs: true }, slab: {} };

  it('is the ground for one with legs, unless it is out on the water', () => {
    expect(standsOf.deck({ kind: 'planks' }, sprites)).toBe('ground');
    expect(standsOf.deck({ kind: 'planks', afloat: true }, sprites)).toBeNull();
    expect(standsOf.deck({ kind: 'slab', floats: 8 }, sprites)).toBe('water');
  });

  it('is its chains for a hung one, and not known for a slab', () => {
    expect(standsOf.deck({ kind: 'slab', hung: 60 }, sprites)).toBe('hangs');
    expect(standsOf.deck({ kind: 'slab' }, sprites)).toBeNull();
  });
});
