import { describe, expect, it } from 'vitest';
import {
  drownedBetween,
  drownedSpan,
  nearestShore,
  overFooting,
} from '../../../src/sim/hazards/flood-shore.js';
import { createFloodGame, floodedTerrain, rowAt } from '../../support/flood-game.js';

const body = { x: 330, min: 0, max: 1152 };

describe('drowned ground', () => {
  it('is given to a raider as a span to leap, as a moat is', () => {
    expect(drownedSpan(floodedTerrain(6), 320)).toEqual({ from: 300, to: 364 });
    expect(drownedSpan(floodedTerrain(-8), 320)).toBeNull();
    expect(drownedSpan({ platforms: [] }, 320)).toBeNull();
  });

  it('bars a way in', () => {
    expect(drownedBetween(floodedTerrain(6), 280, 310)).toBe(true);
    expect(drownedBetween(floodedTerrain(6), 100, 280)).toBe(false);
  });
});

describe('the nearest shore', () => {
  it('is the way on before the way back, and never up on a platform', () => {
    expect(nearestShore(floodedTerrain(6), body)).toMatchObject({ y: rowAt(16), side: 1 });
    expect(nearestShore(floodedTerrain(6), { ...body, x: 430 })).toMatchObject({ y: rowAt(16) });
  });

  it('is kept to the screen, and may be a wade deep if that is all there is', () => {
    const back = nearestShore(floodedTerrain(6), { ...body, max: 350 });
    expect(back).toMatchObject({ y: rowAt(0), side: -1 });
  });

  it('is a high bank where there is no low one', () => {
    const cliffs = {
      ground: [
        [0, 64],
        [300, 64],
        [300, -40],
        [400, -40],
        [400, 64],
        [1100, 64],
      ],
    };
    expect(nearestShore(floodedTerrain(0, { spec: cliffs }), body)).toMatchObject({ y: rowAt(64) });
  });

  it('is none where the water is over everything', () => {
    expect(nearestShore(floodedTerrain(90), body)).toBeNull();
  });
});

describe('a raider dropping in', () => {
  it('comes down on the nearest shore where the flood is over his depth, and nowhere else', () => {
    expect(overFooting(createFloodGame(6).game, 330)).toBeGreaterThan(364);
    expect(overFooting(createFloodGame(6).game, 200)).toBe(200);
    expect(overFooting({ terrain: { platforms: [] } }, 330)).toBe(330);
  });
});
