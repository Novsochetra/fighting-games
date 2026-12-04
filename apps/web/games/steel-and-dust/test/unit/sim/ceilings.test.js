import { describe, expect, it } from 'vitest';
import { bumpCeiling } from '../../../src/sim/fighters/ceilings.js';

const terrain = { ceilings: [{ from: 100, to: 200, bottom: 120 }] };

describe('a solid block overhead', () => {
  it('stops a rising head under it', () => {
    const fighter = { x: 150, y: 148, vy: -5, scale: 1 };

    bumpCeiling(terrain, fighter, { x: 150, y: 153 });

    expect(fighter).toMatchObject({ y: 150, vy: 0 });
  });

  it('lets a body rise beside it, fall under it, or rise on a road without one', () => {
    const beside = { x: 250, y: 152, vy: -5 };
    const falling = { x: 150, y: 152, vy: 2 };
    const open = { x: 150, y: 152, vy: -5 };

    bumpCeiling(terrain, beside, { x: 250, y: 157 });
    bumpCeiling(terrain, falling, { x: 150, y: 150 });
    bumpCeiling({}, open, { x: 150, y: 157 });

    expect([beside.y, falling.y, open.y]).toEqual([152, 152, 152]);
  });
});
