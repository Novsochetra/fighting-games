import { describe, expect, it } from 'vitest';
import { CAGE_AT, DARTS_AT, SHOT_AT } from '../../../src/data/enemies/prism-hunter-places.js';
import { rowOfBars } from '../../../src/sim/bosses/prism-hunter/cage-rows.js';
import { rowOfDarts } from '../../../src/sim/bosses/prism-hunter/darts.js';
import { lineMeets } from '../../../src/sim/bosses/prism-hunter/line-meets.js';
import { shotWay } from '../../../src/sim/bosses/prism-hunter/shot-way.js';
import { seededRandom } from '../../support/seeded-random.js';

const FLOOR = 184;
const LIGHT = 3;
const duel = { left: 1000, right: 1384, middle: 1192 };
const hunterAt = (x, facing) => ({ x, y: FLOOR, facing, duel });
const heroAt = (x) => ({ x: x - 6, y: FLOOR - 32, width: 12, height: 32 });
const everyX = Array.from({ length: 360 }, (_, i) => duel.left + 12 + i);
const SIDES = [
  ['right', hunterAt(1336, -1)],
  ['left', hunterAt(1048, 1)],
];

describe('a line of light', () => {
  const body = heroAt(1100);

  it('meets a body it goes through, level, upright or slanted', () => {
    expect(lineMeets(body, { from: { x: 1000, y: 170 }, to: { x: 1384, y: 170 } }, 3)).toBe(true);
    expect(lineMeets(body, { from: { x: 1100, y: 0 }, to: { x: 1100, y: 184 } }, 3)).toBe(true);
    expect(lineMeets(body, { from: { x: 1040, y: 100 }, to: { x: 1140, y: 200 } }, 3)).toBe(true);
  });

  it('misses a body it goes over, past or stops short of', () => {
    expect(lineMeets(body, { from: { x: 1000, y: 140 }, to: { x: 1384, y: 140 } }, 3)).toBe(false);
    expect(lineMeets(body, { from: { x: 1120, y: 0 }, to: { x: 1120, y: 184 } }, 3)).toBe(false);
    expect(lineMeets(body, { from: { x: 1000, y: 170 }, to: { x: 1080, y: 170 } }, 3)).toBe(false);
    expect(lineMeets(body, { from: { x: 1040, y: 60 }, to: { x: 1200, y: 150 } }, 3)).toBe(false);
  });
});

describe('the way of his mirror shot', () => {
  it.each(SIDES)('from the %s leaves most of the floor free, wherever the hero is', (_, boss) => {
    for (const heroX of everyX) {
      const { legs } = shotWay(boss, heroX);
      const isFree = (x) => !legs.some((leg) => lineMeets(heroAt(x), leg, LIGHT));
      const free = everyX.filter(isFree);
      expect(free.length, `${heroX}`).toBeGreaterThan(everyX.length / 2);
      const nearest = Math.min(...free.map((x) => Math.abs(x - heroX)));
      expect(nearest, `${heroX}`).toBeLessThanOrEqual(45);
    }
  });

  it.each(SIDES)('from the %s hangs a low mirror within a blade of the floor', (_, boss) => {
    for (const heroX of everyX) {
      const low = shotWay(boss, heroX).mirrors.filter(({ isLow }) => isLow);
      expect(low.length).toBeGreaterThan(0);
      low.forEach(({ x, y }) => {
        expect(y).toBe(FLOOR - SHOT_AT.low);
        expect(x).toBeGreaterThan(duel.left);
        expect(x).toBeLessThan(duel.right);
      });
    }
  });
});

describe('a row of star darts', () => {
  it.each(SIDES)('from the %s keeps to the floor, with room to stand between two', (_, boss) => {
    for (const heroX of everyX) {
      const row = rowOfDarts(boss, heroX);
      expect(row).toHaveLength(DARTS_AT.count);
      expect(Math.min(...row)).toBeGreaterThan(duel.left);
      expect(Math.max(...row)).toBeLessThan(duel.right);
    }

    expect(DARTS_AT.apart - DARTS_AT.half * 2).toBeGreaterThan(12);
  });
});

describe('a row of the prism cage', () => {
  const isOpen = (bars, x) => bars.every((bar) => Math.abs(bar - x) >= CAGE_AT.half + 6);

  it('has a gap for each hero, near enough to run to', () => {
    const pick = seededRandom(4);
    for (const x of everyX) {
      const heroes = [{ x }, { x: duel.left + duel.right - x }];
      const { gaps, bars } = rowOfBars(duel, { heroes, pick });
      expect(gaps).toHaveLength(2);
      heroes.forEach((hero, i) => {
        const open = everyX.filter((spot) => isOpen(bars, spot));
        expect(Math.min(...open.map((spot) => Math.abs(spot - hero.x)))).toBeLessThanOrEqual(60);
        expect(isOpen(bars, gaps[i])).toBe(true);
      });
    }
  });

  it('has no room but in the gaps', () => {
    const { gaps, bars } = rowOfBars(duel, { heroes: [{ x: 1200 }], pick: () => 0.5 });
    const open = everyX.filter((x) => isOpen(bars, x));
    open.forEach((x) => expect(Math.abs(x - gaps[0])).toBeLessThan(CAGE_AT.gap + CAGE_AT.apart));
  });

  it('opens in another place than the row before', () => {
    const pick = seededRandom(8);
    let last = [];
    for (let i = 0; i < 40; i++) {
      const { gaps } = rowOfBars(duel, { heroes: [{ x: 1192 }], last, pick });
      last.forEach((gap) => expect(Math.abs(gap - gaps[0])).toBeGreaterThan(10));
      last = gaps;
    }
  });
});
