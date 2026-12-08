import { describe, expect, it } from 'vitest';
import { drawSplashes } from '../../../../src/render/scene/ambient/splashes.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { drawnPieces, fakeFx } from './fx-fakes.js';

const SPLASHES = { kind: 'splashes', plane: 'front', y: 168, perSecond: 9 };
const colors = { rain: '#cde' };
const sprites = fakeFx(['fx-splash-a', 'fx-splash-b', 'fx-ring-a', 'fx-ring-b']);

function piecesAt(tick, own = sprites) {
  const { context, log } = createRecordingContext(null);
  drawSplashes(createPainter(context), { effect: SPLASHES, tick, colors, sprites: own });

  return { pieces: drawnPieces(log), log };
}

describe('rain splashing on the walk line', () => {
  it('runs each splash through its crown, its fall and its rings', () => {
    const seen = new Set(Array.from({ length: 60 }, (_, tick) => piecesAt(tick).pieces).flat());

    expect([...seen].sort()).toEqual(['fx-ring-a', 'fx-ring-b', 'fx-splash-a', 'fx-splash-b']);
  });

  it('keeps about one or two splashes on the screen at a time', () => {
    const counts = Array.from({ length: 120 }, (_, tick) => piecesAt(tick).pieces.length);

    expect(Math.max(...counts)).toBeLessThanOrEqual(3);
    expect(counts.filter((count) => count > 0).length).toBeGreaterThan(100);
  });

  it('flecks the walk line where the painted splash is missing', () => {
    const { log } = piecesAt(1, {});

    expect(log.some((call) => /^fillRect\(\d+,167,2,1\)$/.test(call))).toBe(true);
  });
});
