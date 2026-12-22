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

  it('keeps the color of its water and the reach of its egrets, where the zone names them', () => {
    const heights = new Int16Array(2000);
    const spec = { ...SPEC, wash: 'silt', egrets: 240 };
    const [span] = carveLakes([spec], [ZONE], heights);

    expect(span).toMatchObject({ wash: 'silt', egrets: 240 });
  });

  it('moors its boats in a row from the near bank, each sailing as far as the lead boat must', () => {
    const [longboat, ferry] = layoutBoats([SPEC], [ZONE]);
    const travel = 840 - BOAT_KINDS.longboat.width - BOAT_KINDS.ferry.width - CONVOY_GAP;

    expect(longboat).toMatchObject({ kind: 'longboat', x: 1060, y: BOAT_DECK_Y, phase: 0 });
    expect(ferry.x).toBe(longboat.x + longboat.width + CONVOY_GAP);
    expect(longboat.mooring - longboat.x).toBe(travel);
    expect(ferry.mooring + ferry.width).toBe(1900);
  });

  it('lies on the Tonle Sap and the old canal of Phnom Da alone, its boats on decks level with the road', () => {
    const lakes = MISSIONS.filter((mission) => mission.terrain.water.some((span) => span.lake));

    expect(lakes.map((mission) => mission.theme)).toEqual(['tonleSap', 'phnomDa']);
    expect(lakes[0].boats.length).toBeGreaterThan(1);
  });
});
