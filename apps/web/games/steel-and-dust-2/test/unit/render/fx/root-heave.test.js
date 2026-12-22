import { describe, expect, it } from 'vitest';
import { FX_COLORS } from '../../../../src/art/fx-colors.js';
import { GUARDIAN_MOVES } from '../../../../src/data/enemies/moves/guardian-moves.js';
import { drawRootMark } from '../../../../src/render/fx/bayon-hazards.js';
import { drawRootHeave } from '../../../../src/render/fx/root-heave.js';
import { drawnRects, offGrid, recordingPainter } from './fx-recorder.js';

const MARK_TICKS = GUARDIAN_MOVES.figRoots.roots.underHero;
const rootAt = (time, sprite) => ({ x: 90, y: 184, time, marked: true, sprite });

function heaveRects(time) {
  const { context, log } = recordingPainter();
  drawRootHeave(context, rootAt(time));

  return drawnRects(log);
}

const colours = (rects) => new Set(rects.map((rect) => rect.color));
const lifted = (rects) =>
  Math.min(...rects.filter((rect) => rect.color === FX_COLORS.heaveSlab).map((rect) => rect.y));

describe('the paving over a fig root about to burst', () => {
  it('splits with lit lips and lifts its slabs as the root comes, and never glows', () => {
    const early = heaveRects(-MARK_TICKS + 2);
    const late = heaveRects(-4);

    expect(colours(late)).toContain(FX_COLORS.rootCrack);
    expect(colours(late)).toContain(FX_COLORS.heaveLip);
    expect(lifted(late)).toBeLessThan(lifted(early));
    expect(late.some((rect) => rect.light)).toBe(false);
  });

  it('keeps to the fighters pixel grid', () => {
    for (let time = -MARK_TICKS; time < 0; time += 3) {
      expect(offGrid(heaveRects(time))).toEqual([]);
    }
  });

  it('is the tell of a root drawn from a strip that names it, and the crack of light for any other', () => {
    const drawn = (sprite) => {
      const { painter, log } = recordingPainter();
      drawRootMark(painter, rootAt(-10, sprite));

      return colours(drawnRects(log));
    };

    expect(drawn('spRootStrike')).toContain(FX_COLORS.heaveLip);
    expect(drawn(undefined)).not.toContain(FX_COLORS.heaveLip);
  });
});
