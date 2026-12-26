import { describe, expect, it } from 'vitest';
import { BOAT_KINDS, LAKE, BOAT_DECK_Y } from '../../../src/data/boats.js';
import { CONVOY_GAP, carveLakes, layoutBoats } from '../../../src/data/missions/lakes.js';
import { MISSIONS } from '../../../src/data/missions/index.js';

const ZONE = { left: 1000 };
const SPEC = { lake: [60, 900], boats: ['longboat', 'ferry'] };

describe('a lake on the road', () => {
  it('cuts open water from bank to bank, a little under the road', () => {
    const heights = new Int16Array(2000).fill(184);
    const [span] = carveLakes([{}, SPEC], [{ left: 0 }, ZONE], heights);

    expect(span).toEqual({ from: 1060, to: 1900, level: LAKE.level, lake: true });
    expect(heights[1059]).toBe(184);
    expect(heights[1060]).toBeGreaterThan(LAKE.level);
    expect(heights[1900]).toBe(184);
  });

  it('keeps the color of its water, the reach of its egrets and its shallows, where the zone names them', () => {
    const heights = new Int16Array(2000);
    const named = [
      { wash: 'silt', egrets: 240 },
      { wash: 'teal', egrets: 0, landing: 72 },
    ];

    for (const more of named) {
      const [span] = carveLakes([{ ...SPEC, ...more }], [ZONE], heights);

      expect(span).toMatchObject(more);
    }
  });

  it('says so where its stones stand alone, as the old causeway does before Beng Mealea', () => {
    const [span] = carveLakes([{ ...SPEC, loneStones: true }], [ZONE], new Int16Array(2000));
    const alone = MISSIONS.filter(({ terrain }) => terrain.water.some((one) => one.loneStones));

    expect(span.loneStones).toBe(true);
    expect(alone.map(({ theme }) => theme)).toEqual(['bengMealea']);
  });

  it('moors its boats in a row from the near bank, each sailing as far as the lead boat must', () => {
    const [longboat, ferry] = layoutBoats([SPEC], [ZONE]);
    const travel = 840 - BOAT_KINDS.longboat.width - BOAT_KINDS.ferry.width - CONVOY_GAP;

    expect(longboat).toMatchObject({ kind: 'longboat', x: 1060, y: BOAT_DECK_Y, phase: 0 });
    expect(ferry.x).toBe(longboat.x + longboat.width + CONVOY_GAP);
    expect(longboat.mooring - longboat.x).toBe(travel);
    expect(ferry.mooring + ferry.width).toBe(1900);
  });

  it('lies on the Tonle Sap, the old canal of Phnom Da, round Sambor Prei Kuk, before Beng Mealea and on the baray of Neak Pean alone, its boats on decks level with the road', () => {
    const lakes = MISSIONS.filter((mission) => mission.terrain.water.some((span) => span.lake));

    expect(lakes.map((mission) => mission.theme)).toEqual([
      ...['tonleSap', 'phnomDa', 'samborPreiKuk', 'bengMealea', 'neakPean'],
    ]);
    expect(lakes[0].boats.length).toBeGreaterThan(1);
    expect(lakes[2].boats.length).toBeGreaterThan(1);
  });
});
