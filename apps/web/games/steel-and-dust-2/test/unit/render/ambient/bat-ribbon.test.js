import { describe, expect, it } from 'vitest';
import {
  EVENING_RIBBON,
  FIRST_WISP,
  GONG_WISP,
} from '../../../../src/data/backdrops/phnom-banan-stream.js';
import {
  drawBatRibbon,
  ribbonRow,
  ribbonRuns,
} from '../../../../src/render/scene/ambient/bat-ribbon.js';
import { drawGongRibbon } from '../../../../src/render/scene/ambient/gong-ribbon.js';
import { pictureRecorder, picturesOf } from '../../../support/picture-recorder.js';

const sprites = picturesOf({ 'bat-ribbon': [768, 480], 'bat-wisp': [768, 480] });
const at = { cameraX: 0, tick: 400 };

function drawn(effect, tick) {
  const recorder = pictureRecorder();
  drawBatRibbon(recorder.painter, { effect, tick, sprites });

  return recorder.drawn;
}

describe('the ribbon of bats over the plain', () => {
  it('lies unbroken over the whole picture, no column more than a pixel from the next', () => {
    const runs = ribbonRuns(EVENING_RIBBON, at);
    const end = runs.reduce((x, run) => {
      expect(run.x).toBe(x);

      return x + run.width;
    }, 0);

    expect(end).toBe(384);
    runs.slice(1).forEach((run, i) => {
      expect(Math.abs(run.row - runs[i].row)).toBeLessThanOrEqual(1);
    });
  });

  it('is smaller the farther it has flown', () => {
    const sizes = ribbonRuns(EVENING_RIBBON, at).map(({ size }) => size);

    expect(sizes).toEqual([...sizes].sort((one, other) => other - one));
    expect(new Set(sizes).size).toBe(2);
  });

  it('winds: it lies elsewhere a while later, but never jumps', () => {
    const rows = (tick) => [40, 160, 300].map((x) => ribbonRow(EVENING_RIBBON, x, tick));

    expect(rows(1200)).not.toEqual(rows(0));
    rows(601).forEach((row, i) => {
      expect(Math.abs(row - rows(600)[i])).toBeLessThanOrEqual(1);
    });
  });

  it('flies to the left', () => {
    const [now, later] = [drawn(EVENING_RIBBON, 100), drawn(EVENING_RIBBON, 110)];

    expect(later[0].sourceX - now[0].sourceX).toBe(Math.round(10 * EVENING_RIBBON.speed));
  });

  it('goes on from the start of its strip where that ends', () => {
    const tick = Math.round(700 / EVENING_RIBBON.speed);
    const pieces = drawn(EVENING_RIBBON, tick);
    const width = pieces.reduce((sum, piece) => sum + piece.width, 0);

    expect(width).toBe(384);
    expect(pieces.every(({ sourceX, width: wide }) => sourceX + wide <= 768)).toBe(true);
    expect(pieces.some(({ sourceX }) => sourceX === 0)).toBe(true);
  });

  it('is a thin one from the stair', () => {
    expect(drawn(FIRST_WISP, 50).every(({ name }) => name === 'bat-wisp')).toBe(true);
  });
});

describe('the bats the gong calls out', () => {
  function called(game) {
    const recorder = pictureRecorder();
    drawGongRibbon(recorder.painter, { effect: GONG_WISP, tick: 400, sprites, game });

    return recorder.drawn;
  }

  it('are not seen before it is beaten, nor on the title', () => {
    expect(called(null)).toEqual([]);
    expect(called({ tickCount: 400, gongCalledAt: null })).toEqual([]);
  });

  it('come out from behind the towers and fly on to the left', () => {
    const [soon, later] = [30, 120].map((ticks) =>
      called({ tickCount: 400 + ticks, gongCalledAt: 400 }),
    );
    const left = (pieces) => Math.min(...pieces.map(({ x }) => x));
    const right = (pieces) => Math.max(...pieces.map(({ x, width }) => x + width));

    expect(left(later)).toBeLessThan(left(soon));
    expect(right(soon)).toBe(GONG_WISP.from);
    expect(right(later)).toBe(GONG_WISP.from);
  });
});
