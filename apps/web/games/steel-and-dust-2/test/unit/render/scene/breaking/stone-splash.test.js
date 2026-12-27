import { describe, expect, it } from 'vitest';
import { WADE_COLORS } from '../../../../../src/art/lake-colors.js';
import { PAINTED_THEMES } from '../../../../../src/art/painted-themes/index.js';
import { drawSplash } from '../../../../../src/render/scene/breaking/stone-splash.js';

const LEVEL = 170;
const GREAT = 0;
const SMALL = 7;

function splashAt(age, look = GREAT, colors = WADE_COLORS) {
  const rects = [];
  const context = {
    fillRect(x, y, width, height) {
      rects.push({ x, y, width, height, color: this.fillStyle });
    },
  };
  drawSplash(context, { x: 100, y: LEVEL, age, look, colors });

  return rects;
}

const highest = (rects) => LEVEL - Math.min(LEVEL, ...rects.map(({ y }) => y));
const reach = (rects) => Math.max(...rects.map(({ x }) => Math.abs(x - 100)));

describe('a stone that goes into the water', () => {
  it('throws up a crown and drops, in whole pixels, and higher the greater it is', () => {
    const [great, small] = [GREAT, SMALL].map((look) => splashAt(9, look));

    expect(great.every(({ x, y }) => Number.isInteger(x) && Number.isInteger(y))).toBe(true);
    expect(highest(great)).toBeGreaterThan(8);
    expect(highest(great)).toBeGreaterThan(highest(small));
  });

  it('leaves rings that run out along the water, broken, and then nothing', () => {
    const [young, old] = [splashAt(33), splashAt(42)];

    expect(old.length).toBeGreaterThan(4);
    expect(old.every(({ y }) => y >= LEVEL)).toBe(true);
    expect(reach(old)).toBeGreaterThan(reach(young) - 1);
    expect(splashAt(90)).toEqual([]);
    expect(splashAt(-1)).toEqual([]);
  });

  it('comes up with a torn foot, not on a ruled line', () => {
    const cup = splashAt(3).filter(({ y }) => y < LEVEL);
    const columns = new Set(cup.map(({ x }) => x));
    const onTheWater = new Set(cup.filter(({ y }) => y === LEVEL - 1).map(({ x }) => x));

    expect(onTheWater.size).toBeGreaterThan(0);
    expect(onTheWater.size).toBeLessThan(columns.size);
  });

  it('is as brown as the water of the galleries there, and only a single drop catches the light', () => {
    const { wade } = PAINTED_THEMES.preahKhan.pools.hall;
    const ages = Array.from({ length: 30 }, (_, i) => i * 3);
    const bright = ages.map((age) =>
      splashAt(age, GREAT, wade).filter(({ color }) => color === wade.foam),
    );

    expect(Math.max(...bright.map((lit) => lit.length))).toBe(1);
  });
});
