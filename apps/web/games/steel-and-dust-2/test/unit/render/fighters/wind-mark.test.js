import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { drawWindMark } from '../../../../src/render/fighters/wind-mark.js';
import { boundsOf, drawnRects, recordingPainter } from '../fx/fx-recorder.js';

const FLOOR = 184;

function marked(progress) {
  const { painter, log } = recordingPainter();
  drawWindMark(painter, { from: 100, width: 80, floor: FLOOR, progress, time: 0, facing: 1 });

  return drawnRects(log);
}

const inTone = (rects, tone) => rects.filter(({ color }) => color === FX_COLORS.windWarn[tone]);

describe('the floor a wing is about to sweep', () => {
  it('glows on both sides of its middle, wider as the blow comes', () => {
    const [early, late] = [0.1, 1].map((progress) => boundsOf(inTone(marked(progress), 0)));

    expect(late.right - late.left).toBeGreaterThan(early.right - early.left);
    expect((late.left + late.right) / 2).toBe(140);
  });

  // Bug: its tones were laid over each other as a chessboard.
  it('is whole rows, the hotter tone inside the redder one', () => {
    const [red, warm, hot] = [0, 1, 2].map((tone) => boundsOf(inTone(marked(1), tone)));
    const longest = Math.max(...inTone(marked(1), 1).map(({ width }) => width));

    expect(longest).toBeGreaterThan(60);
    expect(warm.left > red.left && hot.left > warm.left).toBe(true);
    expect(warm.top > red.top && hot.top > warm.top).toBe(true);
  });
});
