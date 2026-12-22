import { describe, expect, it } from 'vitest';
import { isSheltered, stoneInWay } from '../../../src/sim/combat/shelter.js';
import { buildTerrain } from '../../support/terrain-game.js';

const ROAD = 184;
const STONE = [
  [160, 0],
  [160, 16],
  [192, 16],
  [192, 0],
];
const terrain = buildTerrain({ ground: STONE });
const boss = { x: 260, y: ROAD, facing: -1, move: { sheltered: true } };

describe('a stone in the way of a level swing', () => {
  it('is found at the face the swing would strike, and only within its reach', () => {
    const stone = stoneInWay(terrain, boss, 116);

    expect(stone.x).toBeGreaterThan(184);
    expect(stone.x).toBeLessThanOrEqual(192);
    expect(stone.top).toBe(ROAD - 16);
    expect(stoneInWay(terrain, boss, 40)).toBeNull();
    expect(stoneInWay(terrain, { ...boss, facing: 1 }, 116)).toBeNull();
  });

  it('may be a block that landed on the road, but not a low step', () => {
    const level = buildTerrain();
    level.platforms.push({ x: 164, y: ROAD - 32, width: 32, kind: 'fallenBlock' });

    expect(stoneInWay(level, boss, 116).top).toBe(ROAD - 32);
    const step = buildTerrain({
      ground: [
        [160, 0],
        [160, 8],
      ],
    });
    expect(stoneInWay(step, boss, 116)).toBeNull();
  });

  it('shelters who stands behind it, not who stands on it or on this side of it', () => {
    expect(isSheltered(terrain, boss, { x: 150, y: ROAD })).toBe(true);
    expect(isSheltered(terrain, boss, { x: 176, y: ROAD - 16 })).toBe(false);
    expect(isSheltered(terrain, boss, { x: 220, y: ROAD })).toBe(false);
  });

  it('means nothing to a blow that is not a level swing', () => {
    expect(isSheltered(terrain, { ...boss, move: {} }, { x: 150, y: ROAD })).toBe(false);
    expect(isSheltered(undefined, { x: 0 }, { x: 150, y: ROAD })).toBe(false);
  });
});
