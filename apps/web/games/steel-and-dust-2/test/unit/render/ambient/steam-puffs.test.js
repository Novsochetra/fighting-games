import { describe, expect, it } from 'vitest';
import { drawSteamPuffs } from '../../../../src/render/scene/ambient/steam-puffs.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnPieces, fakeFx } from './fx-fakes.js';

function puffsAt(spotX) {
  const { context, log } = createRecordingContext(null);
  const effect = { emitters: [{ x: spotX, y: 150 }] };
  const sprites = fakeFx(['tide-part-0', 'tide-part-3']);
  drawSteamPuffs(createPainter(context), { effect, tick: 0, cameraX: 0, sprites });

  return drawnPieces(log);
}

describe('steam rising in puffs', () => {
  it('keeps four puffs rising from a spot, the last thinning into a ragged one', () => {
    expect(puffsAt(100)).toEqual(['tide-part-0', 'tide-part-0', 'tide-part-0', 'tide-part-3']);
  });

  it('draws nothing for a spot far off the screen', () => {
    expect(puffsAt(2000)).toEqual([]);
  });
});
