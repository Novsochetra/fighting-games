import { describe, expect, it } from 'vitest';
import { FX_SPRITES } from '../../../src/data/fx-sprites.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const SPRITES = new URL('../../../assets/sprites/', import.meta.url);
const FEET = ['pkLeapPuff', 'pkFallPuff', 'pkHeelPuff'];
const PUFFS = [
  ...FEET,
  ...FEET.map((name) => `${name}Stone`),
  'pkHoofPuff',
  'pkWheelDust',
  'pkStepPuff',
];
const upTo = (count) => Array.from({ length: count }, (_, i) => i);

function longestRun(filled) {
  const ends = filled.map((_, i) => i).filter((i) => filled[i] && !filled[i + 1]);

  return Math.max(0, ...ends.map((end) => end - filled.lastIndexOf(false, end)));
}

describe('the small dust of Preah Khan', () => {
  // the painted puffs it is cut from stand on a straight line
  it.each(PUFFS)('has no ruled foot under %s', (name) => {
    const RULED = 18;
    const { frameWidth, frameHeight, frames } = FX_SPRITES[name];
    const strip = readPngAlpha(new URL(`fx/${name}.png`, SPRITES));
    const footOf = (frame) =>
      upTo(frameWidth).map((x) => strip.alpha(frame * frameWidth + x, frameHeight - 1) > 0);

    expect([strip.width, strip.height]).toEqual([frames * frameWidth, frameHeight]);
    expect(upTo(frames).filter((frame) => longestRun(footOf(frame)) >= RULED)).toEqual([]);
  });
});

describe('what is left of the moat’s jars in narrow places', () => {
  const { file, frameWidth, frameHeight } = LAKE_SPRITES.pkBreakables;
  const sheet = readPngAlpha(new URL(`lake/${file}`, SPRITES));
  // the course beside the far winch's jar is this many rows higher than the one it stands on
  const NEXT_COURSE = frameHeight - 8;

  const drawnAt = (cell, x, y) => sheet.alpha(cell * frameWidth + x, y) > 0;

  function sidesOf(cell, firstRow = 0) {
    const rows = upTo(frameHeight).slice(firstRow);
    const columns = upTo(frameWidth).filter((x) => rows.some((y) => drawnAt(cell, x, y)));

    return [columns[0], columns.at(-1)];
  }

  it.each([
    ['on the stump', 42, 29, 0],
    ['by the far winch, on its own course', 34, 25, NEXT_COURSE],
  ])('is no wider %s than the jar stood', (_, whole, broken, firstRow) => {
    const [left, right] = sidesOf(whole);
    const [first, last] = sidesOf(broken, firstRow);

    expect(first).toBeGreaterThanOrEqual(left);
    expect(last).toBeLessThanOrEqual(right);
  });

  it('lies on the next course where it is wider by the far winch', () => {
    const [left, right] = sidesOf(34);
    const [first, last] = sidesOf(25);
    const beside = upTo(last + 1).slice(right + 1);
    const lowest = Math.max(
      ...beside.flatMap((x) => upTo(frameHeight).filter((y) => drawnAt(25, x, y))),
    );

    expect(first).toBeGreaterThanOrEqual(left);
    expect(lowest).toBe(NEXT_COURSE - 1);
  });
});
