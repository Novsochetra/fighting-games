import { describe, expect, it } from 'vitest';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { keepFeetOnFloor } from '../../../src/sim/fighters/stride.js';

const ROAD = MISSIONS.findIndex(({ strides }) => strides);
const OTHER = MISSIONS.findIndex(({ strides }) => !strides);
const { usual, bulwark } = MISSIONS[ROAD].strides;

// a floor at 160 that ends in a drop at 200, and a deck over it from 40 to 100
const heights = Array.from({ length: 400 }, (_, x) => (x <= 200 ? 160 : 192));
const terrain = { heights, platforms: [{ x: 40, y: 112, width: 60 }] };

function strikeAt(x, { missionIndex = ROAD, ...raider }) {
  const man = { x, y: 160, side: 'enemy', state: 'attack', facing: 1, vx: 2, def: {}, ...raider };
  for (let tick = 0; tick < 40; tick++) {
    keepFeetOnFloor({ missionIndex, terrain, fighters: [man] });
  }

  return man;
}

describe('a raider who strikes at the edge of a drop', () => {
  it('keeps the foot he steps out with on the floor', () => {
    expect(strikeAt(196, {})).toMatchObject({ x: 200 - usual, vx: 0 });
    expect(strikeAt(98, { y: 112 }).x).toBe(100 - usual);
    expect(strikeAt(42, { y: 112, facing: -1 }).x).toBe(40 + usual);
  });

  it('keeps further from it with a wider stride', () => {
    expect(strikeAt(196, { def: { sprite: 'bulwark' } }).x).toBe(200 - bulwark);
  });

  it('strikes on where he stands with floor before him, or with his back to the drop', () => {
    expect(strikeAt(150, {})).toMatchObject({ x: 150, vx: 2 });
    expect(strikeAt(196, { facing: -1 }).x).toBe(196);
  });

  it('is left alone in the air, walking, or on another road', () => {
    expect(strikeAt(196, { airborne: true }).x).toBe(196);
    expect(strikeAt(196, { state: 'walk' }).x).toBe(196);
    expect(strikeAt(196, { missionIndex: OTHER }).x).toBe(196);
  });

  it('is no matter for a hero or a boss', () => {
    expect(strikeAt(196, { side: 'player' }).x).toBe(196);
    expect(strikeAt(196, { def: { boss: true } }).x).toBe(196);
  });
});
