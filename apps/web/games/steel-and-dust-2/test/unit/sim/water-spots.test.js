import { describe, expect, it } from 'vitest';
import { SURFACE } from '../../../src/data/ambush.js';
import { landingBeside, waterRowAt } from '../../../src/sim/hazards/water-spots.js';
import { floodedTerrain } from '../../support/flood-game.js';
import { buildTerrain } from '../../support/terrain-game.js';

// two banks 32 over the road's level, a pool between them
const BANKS = {
  ground: [
    [0, 32],
    [300, 32],
    [360, 32],
    [1100, 32],
  ],
  moats: [[300, 360, 'pool']],
};

describe('the water a raider can wait in', () => {
  it("is a pool's, at its own level, and none on dry road", () => {
    const terrain = buildTerrain(BANKS);

    expect(waterRowAt(terrain, 330)).toBe(196);
    expect(waterRowAt(terrain, 200)).toBe(null);
    expect(waterRowAt(buildTerrain({ moats: [[300, 360]] }), 330)).toBe(null);
  });

  it("is a flood's, wherever it stands, over the ground or before it", () => {
    const terrain = floodedTerrain(-8);

    expect(waterRowAt(terrain, 100)).toBe(192);
    expect(waterRowAt(terrain, 330)).toBe(192);
  });
});

describe('where he comes down', () => {
  it('is the bank on the side of the hero, clear of its edge', () => {
    const terrain = buildTerrain(BANKS);
    const left = landingBeside(terrain, 330, 200);
    const right = landingBeside(terrain, 330, 500);

    expect(left.y).toBe(152);
    expect(left.x).toBeLessThanOrEqual(300 - SURFACE.clear);
    expect(right.y).toBe(152);
    expect(right.x).toBeGreaterThanOrEqual(360 + SURFACE.clear);
  });

  it('is the floor right over the water where the flood stands before the road, a step to the hero', () => {
    expect(landingBeside(floodedTerrain(-8), 100, 200)).toEqual({
      x: 100 + SURFACE.landIn,
      y: 184,
    });
    expect(landingBeside(floodedTerrain(-8), 100, 20)).toEqual({ x: 100 - SURFACE.landIn, y: 184 });
  });

  it('is nowhere on a bank too high for his leap, too far off, or with no water', () => {
    const high = { ...BANKS, ground: BANKS.ground.map(([at]) => [at, 32 + SURFACE.reach]) };
    const wide = { ...BANKS, moats: [[250, 450, 'pool']] };

    expect(landingBeside(buildTerrain(high), 330, 200)).toBe(null);
    expect(landingBeside(buildTerrain(wide), 350, 200)).toBe(null);
    expect(landingBeside(buildTerrain(BANKS), 200, 100)).toBe(null);
  });
});
