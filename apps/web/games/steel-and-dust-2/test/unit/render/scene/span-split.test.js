import { describe, expect, it } from 'vitest';
import { SPLIT_COLORS } from '../../../../src/art/heap-colors.js';
import { createPainter } from '../../../../src/render/painter.js';
import { drawSpanSplit, tremblingPlank } from '../../../../src/render/scene/span-split.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const PLANK = { x: 100, y: 152, state: 'whole' };
const splitAt = (share) => ({ share, x: 71, facing: 1 });

const jerks = (share) =>
  Array.from({ length: 240 }, (_, tick) => tremblingPlank(PLANK, splitAt(share), tick)).filter(
    ({ x }) => x !== PLANK.x,
  ).length;

function drawn(split) {
  const { context, log } = createRecordingContext(null);
  drawSpanSplit(createPainter(context), PLANK, split);

  return log;
}

describe('a span being beaten down', () => {
  it('trembles more and more as the split goes through it', () => {
    const [early, half, late] = [0, 0.5, 0.9].map(jerks);

    expect(half).toBeGreaterThan(early);
    expect(late).toBeGreaterThan(half);
  });

  it('fills its bar, which turns red before it drops', () => {
    const { filled, nearly } = SPLIT_COLORS;

    expect(drawn(splitAt(0.4))).toContain(`fillStyle=${filled}`);
    expect(drawn(splitAt(0.9))).toContain(`fillStyle=${nearly}`);
    expect(drawn(splitAt(0.4)).some((line) => line.includes(',12,3)'))).toBe(true);
  });

  it('is drawn as it always was while nobody beats at it', () => {
    expect(tremblingPlank(PLANK, null, 0)).toBe(PLANK);
    expect(drawn(null)).toEqual([]);
  });
});
