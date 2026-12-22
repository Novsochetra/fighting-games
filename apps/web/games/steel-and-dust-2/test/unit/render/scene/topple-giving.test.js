import { describe, expect, it } from 'vitest';
import { SAMBOR_PREI_KUK_TOPPLES } from '../../../../src/data/backdrops/sambor-prei-kuk-topples.js';
import { toppleFrame } from '../../../../src/render/scene/topples.js';

describe('the two pictures a thing gives way in', () => {
  const shownOf = (length, extra) =>
    Array.from({ length }, (_, time) =>
      toppleFrame({ state: 'giving', time, ...extra }, SAMBOR_PREI_KUK_TOPPLES.tower),
    );
  const ticksOf = (shown, frame) => shown.filter((each) => each === frame).length;

  it('are shown 8 and 14 ticks in the usual warning, and share out a longer one alike', () => {
    const usual = shownOf(22);
    const longer = shownOf(36, { give: 36 });

    expect([ticksOf(usual, 2), ticksOf(usual, 3)]).toEqual([8, 14]);
    expect([ticksOf(longer, 2), ticksOf(longer, 3)]).toEqual([14, 22]);
  });
});
