import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { BREAKABLE_KINDS, FALLING_PLANKS, FENCE } from '../../../src/data/lake-hazards.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt, waterAt } from '../../../src/sim/stage/terrain.js';
import { TONLE_SAP } from '../../support/lake-game.js';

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
const zoneOf = (x) => TONLE_SAP.zones.find((zone) => x >= zone.left && x < zone.right);

describe("the Tonle Sap's obstacles", () => {
  it('lie on the Tonle Sap, Phnom Kulen, Ta Prohm, Preah Vihear, Koh Ker, Bokor, Koh Rong, Banteay Srei, Phnom Da, Sambor Prei Kuk, Beng Mealea, Neak Pean, Preah Khan, Banteay Chhmar and Phnom Banan alone, with the logs on a lake only and the gyrocopter on the Tonle Sap', () => {
    for (const mission of MISSIONS.filter((item) => item !== TONLE_SAP)) {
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

  it('stand every breakable on the boardwalk of the village or the market, clear of the water', () => {
    expect(TONLE_SAP.breakables.length).toBeGreaterThanOrEqual(6);
    for (const { x, y, kind } of TONLE_SAP.breakables) {
      const { halfWidth } = BREAKABLE_KINDS[kind];

      expect(['Stilt Village', 'Floating Market']).toContain(zoneOf(x).label);
      expect(y).toBe(groundAt(terrain, x));
      expect(waterAt(terrain, x - halfWidth) ?? waterAt(terrain, x + halfWidth)).toBe(null);
    }
  });

  // even its stumps and a blow's lunge stay on the boards, clear of the gap ahead of it
  it('stand the fence near the end of the deck, on the boards, a short way before a gap', () => {
    const [fence] = TONLE_SAP.fences;
    const gap = TONLE_SAP.terrain.water.find((span) => span.from > fence.x);

    expect(zoneOf(fence.x).label).toBe('Floating Market');
    for (let x = fence.x - FENCE.halfWidth - 12; x <= fence.x + FENCE.halfWidth + 12; x++) {
      expect(waterAt(terrain, x), `${x}`).toBe(null);
    }

    expect(gap.from - fence.x).toBeLessThan(40);
    expect(gap.lake).toBeFalsy();
  });

  it('bridge a village gap with the planks, flush with the road and over both banks', () => {
    const [plank] = TONLE_SAP.fallingPlanks;
    const half = FALLING_PLANKS.width / 2;
    const gap = waterAt(terrain, plank.x);

    expect(zoneOf(plank.x).label).toBe('Stilt Village');
    expect(plank.y).toBe(GROUND_Y);
    expect(gap.from).toBeGreaterThan(plank.x - half);
    expect(gap.to).toBeLessThan(plank.x + half);
  });

  it('send logs and the gyrocopter at the boat chase only', () => {
    const raided = TONLE_SAP.zones.filter((zone) => zone.drift || zone.gyro);

    expect(raided.map((zone) => zone.label)).toEqual(['Boat Chase']);
    expect(raided[0]).toMatchObject({ lake: true, drift: true, gyro: true });
  });
});
