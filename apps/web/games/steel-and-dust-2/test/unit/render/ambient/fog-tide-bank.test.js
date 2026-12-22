import { describe, expect, it } from 'vitest';
import { drawTideBank } from '../../../../src/render/scene/ambient/fog-tide-bank.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnPieces, fakeFx } from './fx-fakes.js';

const TIDE = { front: 200, tick: 0, alpha: 1, share: 1, cameraX: 0, game: null };

function drawBank(sprites, lamps = []) {
  const { context, log } = createRecordingContext(null);
  const drawn = drawTideBank(createPainter(context), { ...TIDE, sprites, effect: { lamps } });

  return { drawn, pieces: drawnPieces(log) };
}

describe('the fog tide as its painted bank', () => {
  it('draws nothing and says so while its pictures load', () => {
    expect(drawBank({})).toEqual({ drawn: false, pieces: [] });
  });

  it('lays the thin bank behind the dense one, and a lamp glows only near the front', () => {
    const sprites = fakeFx(['tide-bank-back', 'tide-bank', 'halo-amber']);
    const { drawn, pieces } = drawBank(sprites, [
      [220, 100],
      [380, 100],
    ]);

    expect(drawn).toBe(true);
    expect(pieces).toEqual(['tide-bank-back', 'tide-bank', 'halo-amber']);
  });
});
