import { describe, expect, it } from 'vitest';
import { BOAT, BOAT_KINDS } from '../../../src/data/boats.js';
import {
  nearestConvoyBoat,
  paceOf,
  ridesBoat,
  sail,
} from '../../../src/sim/hazards/boat-motion.js';
import { planLeap } from '../../../src/sim/brains/enemy/leap.js';

const deck = (x, width) => ({ x, y: 184, width, phase: 0 });
const standing = (x) => ({ x, y: 184, airborne: false, state: 'idle' });

describe('the boats on a lake', () => {
  it('carry whoever stands on the deck, and leave whoever is in the air', () => {
    const boat = deck(100, 80);
    const rider = standing(120);
    const jumper = { ...standing(130), airborne: true };
    const ashore = standing(60);

    sail({ fighters: [rider, jumper, ashore] }, boat, 2);

    expect([boat.x, rider.x, jumper.x, ashore.x]).toEqual([102, 122, 130, 60]);
    expect(ridesBoat(boat, { ...standing(150), state: 'ult' })).toBe(false);
  });

  it('sail on a swell of their own, never stopping or racing', () => {
    const paces = Array.from({ length: 600 }, (_, tickCount) => paceOf({ tickCount }, deck(0, 80)));

    expect(Math.min(...paces)).toBeGreaterThan(BOAT.speed * 0.8);
    expect(Math.max(...paces)).toBeLessThan(BOAT.speed * 1.2);
  });

  it("come alongside the convoy's deck nearest the hero, never a raider's", () => {
    const near = deck(300, 80);
    const raiders = { ...deck(260, 60), raiders: [] };
    const game = { boats: [deck(0, 80), near, raiders] };

    expect(nearestConvoyBoat(game, 290)).toBe(near);
  });
});

describe("a raider's leap on a lake", () => {
  const terrain = {
    heights: new Int16Array(600).fill(330),
    platforms: [deck(100, 80), deck(220, 80)],
    water: [{ from: 0, to: 600, level: 196, lake: true }],
  };
  const raider = (x, facing) => ({ ...standing(x), facing, walkDirection: 1, state: 'walk' });

  it('leaps to the next deck in reach, and walks on along its own', () => {
    expect(planLeap(terrain, raider(176, 1), 400)).toBe(230);
    expect(planLeap(terrain, raider(140, 1), 400)).toBeNull();
  });

  it('never leaps out over open water with no deck in reach', () => {
    expect(planLeap(terrain, raider(296, 1), 600)).toBeNull();
    expect(planLeap(terrain, raider(104, -1), 0)).toBeNull();
  });
});

describe('a boat with a pace of its own', () => {
  it('swells about it as the others do about theirs', () => {
    const paceAt = (kind, tickCount) => paceOf({ tickCount }, { kind, phase: 0 });

    expect(paceAt('pdFerry', 0)).toBe(BOAT_KINDS.pdFerry.speed);
    expect(paceAt('ferry', 0)).toBe(BOAT.speed);
    expect(paceAt('pdFerry', 130)).toBeCloseTo(paceAt('ferry', 130) / BOAT.speed);
  });
});
