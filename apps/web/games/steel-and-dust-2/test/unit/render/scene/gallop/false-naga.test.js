import { describe, expect, it } from 'vitest';
import { FALSE_NAGA } from '../../../../../src/data/gallop-passers.js';
import { createPainter } from '../../../../../src/render/painter.js';
import { drawFalseNaga } from '../../../../../src/render/scene/gallop/swimmers.js';
import { loadLakeSprites } from '../../../../../src/render/scene/lake-sprites.js';
import { withEverySheet } from '../../../../support/every-sheet.js';
import { FakeImage } from '../../../../support/fake-image.js';
import { gallopParts } from '../../../../support/gallop-game.js';
import { createRecordingContext } from '../../../../support/recording-canvas.js';

const sheets = withEverySheet(loadLakeSprites({ createImage: () => new FakeImage(), baseUrl: '' }));
const marks = [0, 900, 1500, 2000].map((way) => ({ way, field: 'lotus' }));

function drawnAt(share, tick = 0) {
  const { context, log } = createRecordingContext(null);
  const way = 2000 + FALSE_NAGA.after + FALSE_NAGA.over * share;
  const { gallop, raft } = gallopParts({ run: { way, marks } });
  drawFalseNaga(createPainter(context), { gallop, raft, sheets, tick });

  return log.filter((call) => call.includes('np-false-naga.png'));
}

describe('the dark shape under the lake', () => {
  it('is drawn once as it passes, and not before or after', () => {
    expect([-0.1, 0.4, 1.1].map((share) => drawnAt(share).length)).toEqual([0, 1, 0]);
  });

  it('is never still: its strokes go on, and all of it rises and sinks', () => {
    const ticks = Array.from({ length: 12 }, (_, i) => i * FALSE_NAGA.period);

    expect(new Set(ticks.map((tick) => drawnAt(0.4, tick)[0])).size).toBeGreaterThan(7);
  });
});
