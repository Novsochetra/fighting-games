import { describe, expect, it } from 'vitest';
import { WADE_COLORS } from '../../../../src/art/lake-colors.js';
import { PAINTED_THEMES } from '../../../../src/art/painted-themes/index.js';
import { MISSIONS } from '../../../../src/data/missions/index.js';
import { channels } from '../../../../src/lib/color.js';
import { poolColors, wadeColors } from '../../../../src/render/scene/pool-colors.js';

const ROAD = 'preahKhan';
const { pool, pools } = PAINTED_THEMES[ROAD];
const { zones } = MISSIONS.find(({ theme }) => theme === ROAD);
const [gallery, moat] = ['gallery', 'moat'].map((name) =>
  zones.find(({ scene }) => scene === name),
);
const TURNS = { from: gallery.left + 860, to: gallery.left + 934 };

const alongTurn = Array.from({ length: TURNS.to - TURNS.from + 1 }, (_, i) =>
  poolColors(ROAD, TURNS.from + i),
);
const partsOf = ({ body, line, glint, strokes }) => [body, line, glint, ...strokes].map(channels);

describe("a zone's own water", () => {
  it('is brown from the galleries’ first screen to the last one before the turn', () => {
    for (const middle of [gallery.left, gallery.left + 283 + 192, TURNS.from]) {
      expect(poolColors(ROAD, middle)).toBe(pools.hall);
    }
  });

  it("turns in twelve steps where its scene says, and ends in the moat's", () => {
    expect(alongTurn[0]).toBe(pools.hall);
    expect(new Set(alongTurn).size).toBe(13);
    expect(alongTurn.at(-2)).not.toBe(pools.moat);
    expect(alongTurn.at(-1)).toBe(pools.moat);
  });

  it('never jumps: each step goes a twelfth of the way, in every colour', () => {
    const steps = [...new Set(alongTurn)].map(partsOf);
    const [first, last] = [steps[0], steps.at(-1)];

    steps.forEach((colors, step) => {
      colors.flat().forEach((channel, i) => {
        const [from, to] = [first.flat()[i], last.flat()[i]];
        expect(Math.abs(channel - (from + ((to - from) * step) / 12))).toBeLessThanOrEqual(0.5);
      });
    });
  });

  it('is told apart by what it is made of alone: its sets name the same parts', () => {
    for (const { pool: usual, pools: own } of Object.values(PAINTED_THEMES)) {
      for (const { wade, ...set } of Object.values(own ?? {})) {
        expect(Object.keys(set).sort()).toEqual(Object.keys(usual).sort());
        expect(set.strokes?.length).toBe(usual.strokes?.length);
        expect(Object.keys(wade).sort()).toEqual(Object.keys(WADE_COLORS).sort());
      }
    }
  });
});

describe('what a road drawn frame after frame costs', () => {
  it('is no new set: a place has the very same one each time', () => {
    const again = alongTurn.map((_, i) => poolColors(ROAD, TURNS.from + i));

    expect(again.every((colors, i) => colors === alongTurn[i])).toBe(true);
    expect(wadeColors(ROAD, TURNS.from + 40)).toBe(wadeColors(ROAD, TURNS.from + 40));
  });
});

describe('water nobody gave colours of its own', () => {
  it("is the theme's pool in every other zone of the road", () => {
    for (const { left, right } of zones.filter((zone) => ![gallery, moat].includes(zone))) {
      expect(poolColors(ROAD, left)).toBe(pool);
      expect(poolColors(ROAD, right - 1)).toBe(pool);
    }
  });

  it("is the theme's pool all along every other road", () => {
    for (const { theme, length } of MISSIONS.filter((mission) => mission.theme !== ROAD)) {
      for (let middle = 0; middle <= length; middle += 96) {
        expect(poolColors(theme, middle)).toBe(PAINTED_THEMES[theme].pool);
        expect(wadeColors(theme, middle)).toBe(WADE_COLORS);
      }
    }
  });

  it('is none on a road without pools, or without a theme', () => {
    expect(poolColors('pineRidge', 500)).toBeUndefined();
    expect(poolColors(undefined, 500)).toBeUndefined();
    expect(wadeColors(undefined, 500)).toBe(WADE_COLORS);
  });
});

describe('what wading leaves on the water', () => {
  it("has the zone's own colours, and goes over with its water", () => {
    expect(wadeColors(ROAD, gallery.left + 444)).toBe(pools.hall.wade);
    expect(wadeColors(ROAD, TURNS.to)).toBe(pools.moat.wade);

    const [red, , blue] = channels(wadeColors(ROAD, TURNS.from + 37).ring);
    const [brown, dusk] = [pools.hall.wade.ring, pools.moat.wade.ring].map(channels);
    expect(red).toBe(Math.round((brown[0] + dusk[0]) / 2));
    expect(blue).toBe(Math.round((brown[2] + dusk[2]) / 2));
  });

  it('has no green in the brown water: red over green over blue', () => {
    for (const color of Object.values(pools.hall.wade)) {
      const [red, green, blue] = channels(color);
      expect(red).toBeGreaterThan(green);
      expect(green).toBeGreaterThan(blue);
    }
  });
});
