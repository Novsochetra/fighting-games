import { describe, expect, it } from 'vitest';
import { drawFogTide } from '../../../../src/render/scene/ambient/fog-tide.js';
import { TIDE } from '../../../../src/render/scene/ambient/fog-tide-shape.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnPieces, fakeFx } from './fx-fakes.js';

const BEAT = { cover: 0.5, period: 1500, hold: 600 };
const HELD = TIDE.warn + TIDE.roll + 10;
const colors = { fogTide: ['#f2f6f4', '#dbe5e6', '#ffc860'] };

function drawTide({ effect = BEAT, tick = HELD, sprites } = {}) {
  const { context, log } = createRecordingContext(null);
  drawFogTide(createPainter(context), { effect, tick, cameraX: 0, colors, game: null, sprites });

  return log;
}

const fillLefts = (log) =>
  log
    .filter((call) => call.startsWith('fillRect('))
    .map((call) => Number(call.slice(9).split(',')[0]));

describe('the fog tide on its own beat', () => {
  it('draws nothing while the air is clear', () => {
    expect(drawTide({ tick: 0 })).toEqual([]);
  });

  it('rolls in over the right of the screen as far as its cover, in rows', () => {
    const lefts = fillLefts(drawTide());

    expect(lefts.length).toBeGreaterThan(100);
    expect(Math.min(...lefts)).toBeGreaterThan(120);
  });

  it('lays the painted bank instead of rows where the road has its pictures', () => {
    const log = drawTide({ sprites: fakeFx(['tide-bank-back', 'tide-bank']) });

    expect(drawnPieces(log)).toEqual(['tide-bank-back', 'tide-bank']);
    expect(fillLefts(log)).toEqual([]);
  });

  it('is gone once its scene ends at the right edge of the screen', () => {
    expect(drawTide({ effect: { ...BEAT, ends: 384 } })).toEqual([]);
  });
});
