import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { BAT_STREAM, SMOKE_CLOUD } from '../../../../src/data/bat-stream.js';
import { PHNOM_BANAN_STREAM } from '../../../../src/data/backdrops/phnom-banan-stream.js';
import { greatBats, looseBats } from '../../../../src/render/scene/bat-stream/loners.js';
import { planePieces, streamClock } from '../../../../src/render/scene/bat-stream/planes.js';
import { smokeCell } from '../../../../src/render/scene/bat-stream/smoke.js';
import { pngSize } from '../../../support/png-size.js';

const fxFolder = fileURLToPath(
  new URL('../../../../assets/backdrops/phnom-banan/fx/', import.meta.url),
);
const sizeOf = (sheet) => pngSize(join(fxFolder, `${sheet}.png`));
const planes = Object.entries(PHNOM_BANAN_STREAM.planes);
const VIEW = 384;

describe('the sheets of the bat stream', () => {
  it.each(planes)('hold six beats of a head, a body and a tail for the %s plane', (_, plane) => {
    const { sheet, head, body, tail, cut, rows } = plane;

    expect(sizeOf(sheet)).toEqual({ width: head + body + tail, height: rows * 6 });
    expect(body % cut).toBe(0);
  });

  it('hold a cell for every lone bat, hole, glow, cloud and flame', () => {
    const { loose, great, hole, glow, smoke, fires } = PHNOM_BANAN_STREAM;

    expect(sizeOf(loose.sheet)).toEqual({ width: loose.cell[0] * 6, height: loose.cell[1] * 3 });
    expect(sizeOf(great.sheet)).toEqual({ width: great.cell[0] * 5, height: great.cell[1] });
    expect(sizeOf(hole.sheet)).toEqual({ width: hole.cell * 3, height: hole.cell * 2 });
    expect(sizeOf(glow.sheet)).toEqual({ width: glow.cell * 3, height: glow.cell * 2 });
    expect(sizeOf(smoke.sheet)).toEqual({ width: smoke.cell[0] * 12, height: smoke.cell[1] * 6 });
    for (const { flame, cell } of Object.values(fires).filter((fire) => fire.flame)) {
      expect(sizeOf(flame)).toEqual({ width: cell * 8, height: cell * 5 });
    }
  });
});

describe('where the stream is in its flurry', () => {
  it('counts from the first tick of the crossing', () => {
    const flurry = { warn: 78, lasts: 170 };

    expect(streamClock({ ...flurry, phase: 'warn', time: 30 })).toEqual({ since: -48, end: 170 });
    expect(streamClock({ ...flurry, phase: 'cross', time: 30 })).toEqual({ since: 30, end: 170 });
    expect(streamClock({ ...flurry, phase: 'clear', time: 30 })).toEqual({ since: 200, end: 170 });
  });
});

describe.each(planes)('the %s plane', (_, plane) => {
  const at = (since, end = 170) => planePieces(plane, { since, end });

  it('enters from the right with its head and is all gone as the light is back', () => {
    expect(at(plane.sets)).toEqual([]);
    const [first] = at(plane.sets + 10);
    expect(first).toMatchObject({ from: 0, x: Math.round(VIEW - plane.speed * 10) });
    expect(at(170 + BAT_STREAM.clear)).toEqual([]);
    expect(at(170 + BAT_STREAM.clear - 50)).not.toEqual([]);
  });

  it('lies in whole pixels, side by side, in a few pieces and never past the picture', () => {
    for (let since = plane.sets; since < 170 + BAT_STREAM.clear; since++) {
      const pieces = at(since);
      expect(pieces.length).toBeLessThanOrEqual(3);
      pieces.forEach(({ x, width, from }, i) => {
        expect([x, width, from].every(Number.isInteger)).toBe(true);
        expect(x).toBeGreaterThanOrEqual(0);
        expect(x + width).toBeLessThanOrEqual(VIEW);
        if (i > 0) {
          expect(x).toBe(pieces[i - 1].x + pieces[i - 1].width);
        }
      });
    }
  });

  it('is the same bats a tick later, only farther left', () => {
    const bodyOf = (since) => at(since, 2000).at(-1);
    const [now, next] = [bodyOf(300), bodyOf(301)];
    const { head, body } = plane;
    const spotOf = ({ from, x }) => (((from - head - x) % body) + body) % body;

    expect(spotOf(next) - spotOf(now)).toBeCloseTo(plane.speed, -1);
  });

  it('is over by then however long the flurry was, and lets one held go without a jump', () => {
    for (let end = 116; end < 300; end += 7) {
      expect(at(end + BAT_STREAM.clear, end)).toEqual([]);
      const held = at(end - BAT_STREAM.ending, Infinity);
      expect(at(end - BAT_STREAM.ending, end)).toEqual(held);
    }
  });

  it('puts its tail on at a clean cut, still out of sight', () => {
    const { head, body, cut, lead } = plane;
    const fresh = [];
    for (let since = 0; since < 400 && !fresh.length; since++) {
      fresh.push(...at(since, 260).filter(({ from }) => from >= head + body));
    }

    const [tail] = fresh;
    expect(tail.x + tail.width).toBe(VIEW);
    const before = at(260 - lead - 1, 260).at(-1);
    expect(before.from).toBeLessThan(head + body);
    expect(cut).toBeLessThan(VIEW);
  });

  it('never ends while it is held', () => {
    for (let since = 500; since < 700; since += 7) {
      const pieces = at(since, Infinity);
      const covered = pieces.reduce((sum, { width }) => sum + width, 0);
      expect(covered).toBe(VIEW);
    }
  });
});

describe('the bats that fly alone', () => {
  it('come a few at a time before the stream, the first at once', () => {
    expect(looseBats('first', { ticks: 12, seed: 1 }).length).toBeGreaterThan(0);
    expect(looseBats('first', { ticks: 12, seed: 1 }).length).toBeLessThan(4);
    expect(looseBats('first', { ticks: 60, seed: 1 }).length).toBeGreaterThan(3);
  });

  it('are never the same two flurries running', () => {
    const rows = (seed) => looseBats('first', { ticks: 50, seed }).map(({ y }) => y);

    expect(rows(1)).not.toEqual(rows(2));
  });

  it('leave the height of the fight free as the great ones cross', () => {
    for (let since = 40; since < 170; since += 5) {
      const bats = greatBats({ since, end: 170, seed: 3 });
      expect(bats.length).toBeLessThanOrEqual(3);
      expect(bats.every(({ y }) => y < 80 || y > 175)).toBe(true);
    }
  });
});

describe('a cloud of smoke', () => {
  it('wells up, rolls and comes apart', () => {
    const cell = (time) => smokeCell({ time, ticks: SMOKE_CLOUD.ticks, seed: 0 });

    expect(cell(0)).toEqual({ row: 0, column: 0 });
    expect(cell(SMOKE_CLOUD.grow - 1)).toEqual({ row: 0, column: 11 });
    expect(cell(90).row).toBe(1);
    expect(cell(SMOKE_CLOUD.ticks - 1)).toEqual({ row: 2, column: 11 });
  });
});
