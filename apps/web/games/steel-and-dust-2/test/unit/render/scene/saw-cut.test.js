import { describe, expect, it } from 'vitest';
import { SAW_CUT_COLORS } from '../../../../src/art/heap-colors.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawSawCut, tremblingPlank } from '../../../../src/render/scene/saw-cut.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const PLANK = { x: 100, y: 152, state: 'whole' };
const cutAt = (share) => ({ share, x: 71, facing: 1 });

const jerks = (share) =>
  Array.from({ length: 240 }, (_, tick) => tremblingPlank(PLANK, cutAt(share), tick)).filter(
    ({ x }) => x !== PLANK.x,
  ).length;

function drawn(cut) {
  const { context, log } = createRecordingContext(null);
  drawSawCut(createPainter(context), PLANK, cut);

  return log;
}

describe('a span being sawn', () => {
  it('trembles more and more as the cut goes through it', () => {
    const [early, half, late] = [0, 0.5, 0.9].map(jerks);

    expect(half).toBeGreaterThan(early);
    expect(late).toBeGreaterThan(half);
  });

  it('fills its bar, which turns red before it drops', () => {
    const { sawn, nearly } = SAW_CUT_COLORS;

    expect(drawn(cutAt(0.4))).toContain(`fillStyle=${sawn}`);
    expect(drawn(cutAt(0.9))).toContain(`fillStyle=${nearly}`);
    expect(drawn(cutAt(0.4)).some((line) => line.includes(',12,3)'))).toBe(true);
  });

  it('is drawn as it always was while nobody saws at it', () => {
    expect(tremblingPlank(PLANK, null, 0)).toBe(PLANK);
    expect(drawn(null)).toEqual([]);
  });
});
