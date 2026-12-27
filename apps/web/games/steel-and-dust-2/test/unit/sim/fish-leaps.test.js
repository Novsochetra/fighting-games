import { describe, expect, it } from 'vitest';
import { LAKE_LIFE } from '../../../src/data/lake-life.js';
import { fishLeapX, updateFishLeap } from '../../../src/sim/hazards/fish-leaps.js';

const lake = [{ from: 0, to: 2000, lake: true }];
const FISH_HALF_WIDTH = 13;

function lakeGame({ water = lake, boats } = {}) {
  const convoy = boats ?? [
    { x: 600, width: 168 },
    { x: 790, width: 112 },
  ];

  return {
    tickCount: LAKE_LIFE.leapEvery * 3,
    player: { x: 700 },
    boats: convoy,
    terrain: { water },
    fishLeap: null,
  };
}

const periodsOf = (game, count) =>
  Array.from({ length: count }, (_, period) => {
    game.tickCount = period * LAKE_LIFE.leapEvery;
    updateFishLeap(game);

    return game.fishLeap;
  });

describe('a fish leaping by the convoy', () => {
  it('springs from open lake beyond the lead or the rear hull, clear of both', () => {
    const game = lakeGame();
    const leaps = periodsOf(game, 30);

    expect(new Set(leaps.map((leap) => leap.lead))).toEqual(new Set([true, false]));
    for (const leap of leaps) {
      const x = fishLeapX(game, leap);

      expect(leap.open).toBe(true);
      expect(x + FISH_HALF_WIDTH < 600 || x - FISH_HALF_WIDTH > 902, `${x}`).toBe(true);
    }
  });

  it('is placed once a leap and rides with its hull as the convoy sails on', () => {
    const game = lakeGame();
    updateFishLeap(game);
    const leap = game.fishLeap;
    const before = fishLeapX(game, leap);

    game.boats.forEach((boat) => {
      boat.x += 9;
    });
    game.tickCount += LAKE_LIFE.leapTicks;
    updateFishLeap(game);

    expect(game.fishLeap).toBe(leap);
    expect(fishLeapX(game, leap)).toBe(before + 9);
  });

  it("keeps its spot by either end while a raiders' boat races in beside the convoy", () => {
    const game = lakeGame();
    const leaps = [
      { lead: true, reach: 30 },
      { lead: false, reach: 30 },
    ];
    const alone = leaps.map((leap) => fishLeapX(game, leap));
    const raiders = { x: 1300, width: 120, raiders: [] };
    game.boats.push(raiders);

    for (const x of [1300, 1100, 900]) {
      raiders.x = x;

      expect(leaps.map((leap) => fishLeapX(game, leap))).toEqual(alone);
    }
  });

  it('leaps from the other end when one lies over a pier, and not at all when both do', () => {
    const atFarPier = lakeGame({ water: [{ from: 0, to: 902, lake: true }] });
    const moored = lakeGame({ water: [{ from: 600, to: 902, lake: true }] });

    expect(periodsOf(atFarPier, 20).every((leap) => leap.open && !leap.lead)).toBe(true);
    expect(periodsOf(moored, 20).some((leap) => leap.open)).toBe(false);
  });

  it("leaps nowhere near the pier's posts, even as the lead hull sails on toward it", () => {
    const justShort = lakeGame({ water: [{ from: 0, to: 1005, lake: true }] });

    expect(periodsOf(justShort, 30).some((leap) => leap.lead)).toBe(false);
  });

  it("closes an end where a raiders' boat lies alongside it or could race over the fish", () => {
    const docked = lakeGame();
    docked.boats.push({ x: 880, width: 88, raiders: [] });
    const racing = lakeGame();
    racing.boats.push({ x: 1040, width: 88, raiders: [] });

    for (const game of [docked, racing]) {
      expect(periodsOf(game, 30).every((leap) => leap.open && !leap.lead)).toBe(true);
    }
  });

  it("leaps clear of the rear longboat's stern, which curls out behind its deck", () => {
    const game = lakeGame({
      boats: [
        { kind: 'longboat', x: 600, width: 168 },
        { kind: 'ferry', x: 790, width: 112 },
      ],
    });
    const rear = periodsOf(game, 40).filter((leap) => !leap.lead);

    expect(rear.length).toBeGreaterThan(0);
    for (const leap of rear) {
      expect(fishLeapX(game, leap) + FISH_HALF_WIDTH, `${leap.reach}`).toBeLessThan(600 - 19);
    }
  });

  it('has no leap on a road without a convoy', () => {
    const game = lakeGame({ boats: [] });
    updateFishLeap(game);

    expect(game.fishLeap.open).toBe(false);
  });
});
