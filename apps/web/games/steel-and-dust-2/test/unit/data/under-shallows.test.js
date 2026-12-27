import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { POOL_LEVEL, isUnderShallows, standsInWater } from '../../../src/data/missions/moats.js';

const BED = POOL_LEVEL + 8;
const road = {
  shallows: [
    { from: 100, to: 200 },
    { from: 300, to: 400, wade: 0.85, level: POOL_LEVEL + 1 },
  ],
};

describe('a floor under the shallows', () => {
  it('is one lower than the water of a pool, between their banks', () => {
    expect(isUnderShallows(road, { x: 150, floor: BED })).toBe(true);
    expect(isUnderShallows(road, { x: 150, floor: POOL_LEVEL })).toBe(false);
    expect(isUnderShallows(road, { x: 200, floor: BED })).toBe(false);
  });

  it('is not one of waded water, which has a line of its own', () => {
    expect(isUnderShallows(road, { x: 350, floor: BED })).toBe(false);
  });

  it('wets feet only on a road that asks for it', () => {
    expect(standsInWater(road, { x: 150, floor: BED })).toBe(false);
    expect(standsInWater({ ...road, wades: true }, { x: 150, floor: BED })).toBe(true);
  });

  it('is under no stone that falls at Beng Mealea: hers burst in dust, as they were made', () => {
    const { shallows, fallingBlocks } = MISSIONS.find(({ theme }) => theme === 'bengMealea');

    expect(fallingBlocks.filter((block) => isUnderShallows({ shallows }, block))).toEqual([]);
  });
});
