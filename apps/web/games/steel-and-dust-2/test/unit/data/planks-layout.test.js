import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { HILL_BRIDGE, bridgeHeadOf } from '../../../src/data/missions/specs/21-phnom-da-bridge.js';
import { layoutFallingPlanks } from '../../../src/data/missions/planks-layout.js';

const ZONE = { left: 1000 };
const LEVEL = { heights: null, platforms: [], water: [] };
const lay = (fallingPlanks) => layoutFallingPlanks([{ fallingPlanks }], [ZONE], LEVEL);

describe('the falling planks of a road', () => {
  it('lie flush with the bank beside their gap when only their middle is written', () => {
    expect(lay([322])).toEqual([{ x: 1322, y: GROUND_Y }]);
  });

  it('lie at a rise of their own, each knowing its place in the bridge it is part of', () => {
    expect(
      lay([
        [-224, 48],
        [-160, 48],
        [40, 48],
      ]),
    ).toEqual([
      { x: 776, y: GROUND_Y - 48, place: 0 },
      { x: 840, y: GROUND_Y - 48, place: 1 },
      { x: 1040, y: GROUND_Y - 48, place: 0 },
    ]);
  });

  it('are none on a road that writes none', () => {
    expect(layoutFallingPlanks([{}], [ZONE], LEVEL)).toEqual([]);
  });
});

describe('the rope bridge to the hill', () => {
  const [[from, to]] = HILL_BRIDGE.gullies;

  it('spans its gap end to end, level, in the places its sheet has', () => {
    const planks = lay(HILL_BRIDGE.fallingPlanks);

    expect(planks.map((plank) => plank.place)).toEqual([0, 1, 2, 3]);
    expect(planks[0].x - 32 - ZONE.left).toBe(from);
    expect(planks[3].x + 32 - ZONE.left).toBe(to);
    expect(new Set(planks.map((plank) => plank.y)).size).toBe(1);
  });

  it("starts from a post on the village's ground, on the bank side of the gap", () => {
    const [[at]] = bridgeHeadOf(1152);

    expect(at).toBeLessThan(1152 + 300 + from);
    expect(at).toBeGreaterThan(1152);
  });
});
