import { describe, expect, it } from 'vitest';
import { BREAKABLE_KINDS } from '../../../src/data/lake-hazards.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { floorBelow, waterAt } from '../../../src/sim/stage/terrain.js';

const TONLE_SAP = MISSIONS.find((mission) => mission.theme === 'tonleSap');
const { terrain } = TONLE_SAP;
// Phnom Kulen sets the same jars, stakes and planks along its trail in its own art, Ta Prohm
// its jars and its root curtain, Preah Vihear its own on the climb, and Koh Ker
// its looters' crates, jars and sacks and the palisade in the Red Gate, Bokor and Koh Rong their
// own on the way, Banteay Srei and Sambor Prei Kuk the raiders' crates, jars and baskets of loot,
// Phnom Da the village's jars and pots, Beng Mealea the raiders' stores, their thorns and the old grey
// spans, Neak Pean its jars, crates, baskets, stakes and bamboo boardwalk, Preah Khan its jars,
// crates, sugar tubs and rice sacks, its gate and barricade, its rope bridge and roof stones, and
// Banteay Chhmar its jars, fence and boards
// Phnom Banan its jars and crates, its palisade, its sagging span and its cliff path
const others = MISSIONS.filter(
  (mission) =>
    ![
      TONLE_SAP.name,
      'Phnom Kulen',
      'Ta Prohm',
      'Preah Vihear',
      'Koh Ker',
      'Bokor Mountain',
      'Koh Rong',
      'Banteay Srei',
      'Phnom Da',
      'Sambor Prei Kuk',
      'Beng Mealea',
      'Neak Pean',
      'Preah Khan',
      'Banteay Chhmar',
      'Phnom Banan',
    ].includes(mission.name),
);
const zoneOf = (x) => TONLE_SAP.zones.find((zone) => x < zone.right);

describe("the Tonle Sap's obstacles", () => {
  it('lie on the Tonle Sap, Phnom Kulen, Ta Prohm, Preah Vihear, Koh Ker, Bokor, Koh Rong, Banteay Srei, Phnom Da, Sambor Prei Kuk, Beng Mealea, Neak Pean, Preah Khan, Banteay Chhmar and Phnom Banan alone, with the logs on a lake only and the gyrocopter nowhere for now', () => {
    for (const mission of MISSIONS) {
      expect(
        mission.zones.some((zone) => zone.gyro || (zone.drift && !zone.lake)),
        mission.name,
      ).toBe(false);
    }

    for (const mission of others) {
      expect(mission.breakables, mission.name).toEqual([]);
      expect(mission.fences, mission.name).toEqual([]);
      expect(mission.fallingPlanks, mission.name).toEqual([]);
      expect(
        mission.zones.some((zone) => zone.drift || zone.gyro),
        mission.name,
      ).toBe(false);
    }
  });

  it("stand every breakable on boards or a bank of the Tonle Sap's road, clear of the water", () => {
    expect(TONLE_SAP.breakables.length).toBeGreaterThanOrEqual(6);
    for (const { x, y, kind } of TONLE_SAP.breakables) {
      const { halfWidth } = BREAKABLE_KINDS[kind];

      expect(zoneOf(x).tiles, zoneOf(x).label).toBeDefined();
      expect(y).toBe(floorBelow(terrain, x, y));
      expect(waterAt(terrain, x - halfWidth) ?? waterAt(terrain, x + halfWidth)).toBe(null);
    }
  });
});
