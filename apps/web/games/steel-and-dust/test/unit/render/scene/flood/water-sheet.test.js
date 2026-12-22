import { describe, expect, it } from 'vitest';
import {
  MARKS,
  RUSH,
  SHEET,
  STRIPS,
  drawStrip,
  layRush,
  layStrip,
  stampMark,
} from '../../../../../src/render/scene/flood/water-sheet.js';
import { sketchContext } from '../../../../support/flood-art.js';

const SMALL = { name: 'strip', width: 100, height: 20 };
const WATER = { name: 'water', ...SHEET };

function drawnBy(draw, image, ...how) {
  const context = sketchContext();
  draw(context, image, ...how);

  return context.drawn.map(({ at }) => at);
}

describe("a water's sheet", () => {
  it('holds every part once, none over another or past its foot', () => {
    const rows = [
      ...Object.values(STRIPS).map(([top, tall, frames]) => [top, top + tall * frames]),
      [RUSH.top, RUSH.top + RUSH.height * RUSH.frames],
      ...Object.values(MARKS).map(([top, width, tall, frames]) => [
        top,
        top + tall * Math.ceil(frames / Math.floor(SHEET.width / width)),
      ]),
    ].sort(([one], [other]) => one - other);

    rows.slice(1).forEach(([top], i) => expect(top).toBeGreaterThanOrEqual(rows[i][1]));
    expect(rows.at(-1)[1]).toBeLessThanOrEqual(SHEET.height);
  });
});

describe('a strip', () => {
  it('is tiled along the world without a gap, sliding with its shift', () => {
    const runs = drawnBy(drawStrip, SMALL, { from: 150, to: 330, y: 40, shift: 30 });
    expect(runs.map((at) => [at[0], at[4], at[4] + at[6]])).toEqual([
      [20, 150, 230],
      [0, 230, 330],
    ]);
  });

  it('may be only some of its rows', () => {
    const [at] = drawnBy(drawStrip, SMALL, { from: 0, to: 50, y: 40, top: 12, rows: 30 });
    expect(at).toEqual([0, 12, 50, 8, 0, 40, 50, 8]);
  });

  it('plays round its frames and never shows a row of the next', () => {
    const [top, tall, frames] = STRIPS.silk;
    const place = { name: 'silk', from: 0, to: 100, y: 0 };
    const topAt = (time, more) => drawnBy(layStrip, WATER, { ...place, time, ...more })[0];
    expect([0, 1.9, frames, -1].map((time) => topAt(time)[1])).toEqual([
      top,
      top + tall,
      top,
      top + tall * (frames - 1),
    ]);
    expect(topAt(0, { skip: 22 }).slice(1, 4)).toEqual([top + 22, 100, tall - 22]);
  });
});

describe('what is stamped on the water', () => {
  it('is one frame of the mark, its own waterline on the row it is given', () => {
    const [top, width, height, , line] = MARKS.wade;
    const [at] = drawnBy(stampMark, WATER, { name: 'wade', frame: 2, left: 30.4, row: 90 });
    expect(at).toEqual([width * 2, top, width, height, 30, 90 - line, width, height]);
  });

  it('has frames that run on in a second row where one has no room for them', () => {
    const [top, width, height, frames] = MARKS.surge;
    const cuts = Array.from({ length: frames }, (_, frame) => {
      const [[x, y]] = drawnBy(stampMark, WATER, { name: 'surge', frame, left: 0, row: 0 });

      return [x, y];
    });
    expect(cuts).toEqual([
      [0, top],
      [width, top],
      [width * 2, top],
      [0, top + height],
    ]);
  });

  it('runs down to the left or the right, in waves of their own', () => {
    const run = { from: 250, to: 270, row: 100, time: 1 };
    const left = drawnBy(layRush, WATER, { ...run, rightward: false });
    const right = drawnBy(layRush, WATER, { ...run, rightward: true });
    expect(left.map((at) => [at[0], at[4], at[2]])).toEqual([
      [506, 250, 6],
      [256, 256, 14],
    ]);
    expect(right[0][1]).toBe(left[0][1] + (RUSH.height * RUSH.frames) / 2);
    expect(left[0][5]).toBe(100 - RUSH.line);
  });
});
