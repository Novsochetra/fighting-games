import { describe, expect, it } from 'vitest';
import { STONE_BOSSES } from '../../../../src/data/enemies/types/stone-bosses.js';
import { drawFloaters } from '../../../../src/render/fx/floaters.js';
import { drawBanner } from '../../../../src/render/hud/alerts.js';
import { createPainter } from '../../../../src/render/painter.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';

const DARK = 'fillStyle=#140f1a';

function darkPasses(drawOn) {
  const { context, log } = createRecordingContext(null);
  drawOn(createPainter(context));

  return log.filter((call) => call === DARK).length;
}

const bannerOver = (boss) => (painter) =>
  drawBanner(painter, {
    boss,
    banner: { text: 'Singha', sub: 'Final boss', color: 'red', time: 100, startTime: 120 },
  });

describe("the words of the lions' fight, over brick of their own colour", () => {
  it("edges the lions' name and leaves every other boss's as it was", () => {
    expect(darkPasses(bannerOver({ def: STONE_BOSSES.singha }))).toBe(4);
    expect(darkPasses(bannerOver({ def: {} }))).toBe(2);
    expect(darkPasses(bannerOver(null))).toBe(2);
  });

  it('edges a call to jump, never a damage number', () => {
    const floater = { x: 0, y: 0, text: 'Jump!', color: 'gold', time: 10 };
    const passes = (big, edged) =>
      darkPasses((painter) => drawFloaters(painter, [{ ...floater, big }], { edged }));
    expect(passes(true, true)).toBe(2);
    expect(passes(false, true)).toBe(1);
    expect(passes(true, undefined)).toBe(1);
  });
});
