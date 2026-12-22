import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../src/data/boats.js';
import { carries, sail } from '../../../src/sim/hazards/boat-motion.js';
import { createBoats } from '../../../src/sim/hazards/boats.js';
import { blockWall } from '../../../src/sim/fighters/terrain-motion.js';

const standing = (x, y = 184) => ({ x, y, airborne: false, state: 'idle' });
const ferryAt = (x) => createBoats([{ kind: 'pdFerry', x, y: 184, width: 112, phase: 0 }])[0];

describe('a boat with a roof over its deck', () => {
  it('lays each roof as a deck of its own over the planks', () => {
    const { roofs } = ferryAt(100);
    const laid = BOAT_KINDS.pdFerry.roofs.map(([left, width, rise]) => ({
      x: 100 + left,
      y: 184 - rise,
      width,
      roof: true,
    }));

    expect(roofs).toEqual(laid);
  });

  it('lets feet step off a roof down to the deck, and never off the boat into the lake', () => {
    const ferry = ferryAt(100);
    const [canopy, sacks] = ferry.roofs;
    const lake = { lake: true, from: 0, to: 600, level: 196 };
    const terrain = { platforms: [ferry, ...ferry.roofs], water: [lake], heights: null };
    const stopped = (y, from, to) =>
      blockWall(terrain, { ...standing(to, y), side: 'player' }, { x: from, y });

    expect(stopped(sacks.y, sacks.x + sacks.width, sacks.x + sacks.width + 2)).toBe(0);
    expect(stopped(canopy.y, canopy.x, canopy.x - 2)).toBe(0);
    expect(stopped(canopy.y, canopy.x + canopy.width, canopy.x + canopy.width + 2)).toBe(1);
  });

  it('gives no roof to a boat that has none', () => {
    const [punt] = createBoats([{ kind: 'pdPunt', x: 0, y: 178, width: 88 }]);

    expect(punt).not.toHaveProperty('roofs');
  });

  it('takes the roof, whoever stands on it and whoever jumps over it along as it sails', () => {
    const ferry = ferryAt(100);
    const [roof] = ferry.roofs;
    const up = standing(roof.x + 10, roof.y);
    const jumping = { ...standing(130, 150), airborne: true };
    const overboard = { ...standing(130, 200), airborne: true };
    const ashore = standing(60);

    sail({ fighters: [up, jumping, overboard, ashore] }, ferry, 3);

    expect([ferry.x, roof.x - ferry.x]).toEqual([103, BOAT_KINDS.pdFerry.roofs[0][0]]);
    expect([up.x, jumping.x, overboard.x, ashore.x]).toEqual([roof.x + 10, 133, 130, 60]);
  });

  it('carries a jump only over a boat that takes the air along', () => {
    const jumping = { ...standing(130, 150), airborne: true };

    expect(carries(ferryAt(100), jumping)).toBe(true);
    expect(carries({ kind: 'pdPunt', x: 100, y: 184, width: 88 }, jumping)).toBe(false);
  });
});
