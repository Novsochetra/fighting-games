import { describe, expect, it } from 'vitest';
import { DRY_LAKE_WADE_COLORS } from '../../../../../src/art/dry-lake-colors.js';
import { WADE_COLORS } from '../../../../../src/art/lake-colors.js';
import { drawWading } from '../../../../../src/render/scene/wading/draw-wading.js';

const POOL = [100, 300, 174];

function marksOf({ boats = [], devils = [], cameraX = 0, pools = [POOL], fx = {} } = {}) {
  const marks = [];
  const pictures = [];
  const context = {
    fillRect: (x, y, width) => marks.push({ x, y, width, color: context.fillStyle }),
    drawImage: (...args) => pictures.push(args),
  };
  const game = { boats, lakeRaid: { devils } };
  drawWading(context, pools, { zone: { left: 0 }, cameraX, tick: 40, game, fx });

  return { marks, pictures };
}

const bull = { kind: 'elephant', x: 130, y: 112, width: 104, way: 40, moving: true, dry: true };
const wet = { 'bull-wet': { image: { width: 28 * 196, height: 20 } } };

describe('what wades a pool', () => {
  it('marks the water, and only inside the pool', () => {
    const { marks } = marksOf({ boats: [{ ...bull, x: 60 }] });

    expect(marks.length).toBeGreaterThan(10);
    expect(marks.every(({ x, width }) => x >= 100 && x + width <= 300)).toBe(true);
  });

  it('shows a green pool in its own colours, and one that names others in those', () => {
    const colorsOf = (pools) =>
      new Set(marksOf({ boats: [bull], pools }).marks.map((at) => at.color));
    const [green, dry] = [colorsOf([POOL]), colorsOf([[...POOL, 'dryLake']])];

    expect([...green].every((color) => Object.values(WADE_COLORS).includes(color))).toBe(true);
    expect([...dry].every((color) => Object.values(DRY_LAKE_WADE_COLORS).includes(color))).toBe(
      true,
    );
    expect([...dry].some((color) => green.has(color))).toBe(false);
  });

  it('leaves the water alone on the dry bed, on a lake of its own, or once it lies on its side', () => {
    expect(marksOf().marks).toEqual([]);
    expect(marksOf({ boats: [{ ...bull, x: 600 }] }).marks).toEqual([]);
    expect(marksOf({ boats: [{ ...bull, kind: 'longboat', dry: false }] }).marks).toEqual([]);
    expect(marksOf({ boats: [{ ...bull, state: 'tipped' }] }).marks).toEqual([]);
  });

  it('wets the legs no higher than the row the water begins on', () => {
    const { pictures } = marksOf({ boats: [bull], fx: wet });
    const [, , , , , , top, , height] = pictures[0];

    expect(pictures).toHaveLength(1);
    expect(top + height).toBe(174);
  });

  // Bug: the bull's legs ended in one level line on the last water of the dry lake.
  it('is lapped by strokes that begin over the first row of the dry lake, round his trunk a row lower', () => {
    const fx = { 'leg-laps': { image: { width: 3 * 26, height: 4 } } };
    const lapsOf = (boat, pool) =>
      marksOf({ boats: [boat], pools: [pool], fx }).pictures.map(([, , , , , x, y]) => ({ x, y }));
    const laps = lapsOf(bull, [...POOL, 'dryLake']);

    expect(new Set(laps.map(({ y }) => y))).toEqual(new Set([172, 173]));
    expect(new Set(laps.map(({ x }) => x)).size).toBe(5);
    expect(lapsOf({ ...bull, x: 60 }, [...POOL, 'dryLake']).length).toBeLessThan(5);
    expect(lapsOf(bull, POOL)).toEqual([]);
  });

  // Bug: the tip of his trunk stayed dry and ended in a level line on the water.
  it('is lapped round the tip of his trunk too, unless he raises it', () => {
    const fx = { 'leg-laps': { image: { width: 3 * 26, height: 4 } } };
    const tipsOf = (boat) =>
      marksOf({ boats: [boat], pools: [[...POOL, 'dryLake']], fx })
        .pictures.filter(([, , , width]) => width === 14)
        .map(([, , , , , x]) => x);

    const [left, again] = tipsOf(bull);
    expect(Math.abs(left + 7 - (bull.x + 100))).toBeLessThanOrEqual(4);
    expect(again).toBe(left);
    expect(tipsOf(bull)).toHaveLength(2);
    expect(tipsOf({ ...bull, calledAt: 0 })).toEqual([]);
  });

  it('dries again on the way', () => {
    expect(marksOf({ boats: [{ ...bull, x: 480 }], fx: wet }).pictures).toEqual([]);
  });

  it('is stirred where a dust devil crosses, and only inside the pool', () => {
    const stirredAt = (x) => marksOf({ devils: [{ x, time: 60 }] }).marks;

    expect(stirredAt(200).length).toBeGreaterThan(0);
    expect(stirredAt(295).every(({ x, width }) => x >= 100 && x + width <= 300)).toBe(true);
    expect(stirredAt(400)).toEqual([]);
  });
});
