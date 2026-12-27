import { describe, expect, it } from 'vitest';
import { drawBeats, drawStroke } from '../../../../src/render/fighters/wing-gusts.js';
import { FX_SPRITES } from '../../../../src/data/fx-sprites.js';

const SHEETS = ['krutDustGust', 'krutDustGustLeft'];
const FLOOR = 184;
// the step he hovers at in the first half of his fight: the house base, 8 px over the floor before it
const STEP = 263;
const floorAt = (x) => (x >= STEP ? FLOOR - 8 : FLOOR);

function dust(draw, { move = { startup: 0, strokeAt: 0 }, ...own }) {
  const drawn = [];
  const context = {
    drawImage: (image, ...box) =>
      drawn.push({ name: image.name, x: box[4], y: box[5], width: box[6], height: box[7] }),
  };
  const sheets = {
    ready: Object.fromEntries(SHEETS.map((name) => [name, true])),
    images: Object.fromEntries(SHEETS.map((name) => [name, { name }])),
  };
  const fighter = { facing: -1, scale: 1, y: FLOOR, move, ...own };
  draw({ context }, sheets, { fighter, floor: floorAt(fighter.x), floorAt });

  return drawn;
}

describe("the dust Krut's wings drive along the floor", () => {
  it('is lower than a knee', () => {
    for (const name of SHEETS) {
      expect(FX_SPRITES[name].frameHeight).toBeLessThanOrEqual(14);
    }
  });

  it('runs before him with the strip of the side he faces', () => {
    const [left, right] = [-1, 1].map((facing) =>
      dust(drawStroke, { x: 200, facing, moveTime: 6 }),
    );

    expect(new Set(left.map(({ name }) => name))).toEqual(new Set(['krutDustGustLeft']));
    expect(new Set(right.map(({ name }) => name))).toEqual(new Set(['krutDustGust']));
    expect(Math.min(...left.map(({ x }) => x))).toBeLessThan(Math.min(...right.map(({ x }) => x)));
  });

  // Bug: it rose on the house base he hovers over, climbed down the step and stood on both sides of it like small tents.
  it('rises past the step he hovers at in the gale, all of it on the one floor', () => {
    const ages = Array.from({ length: 40 }, (_, i) => 8 + i);
    const drawn = ages.flatMap((moveTime) => dust(drawBeats, { x: 312, moveTime }));

    expect(drawn.length).toBeGreaterThan(20);
    expect(drawn.every(({ x, width }) => x + width <= STEP)).toBe(true);
    expect(drawn.every(({ y, height }) => y + height <= FLOOR + 1)).toBe(true);
  });
});
