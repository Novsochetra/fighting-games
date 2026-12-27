import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../src/config.js';
import { clearLayout } from '../../../src/render/hud/clear-layout.js';
import { layoutCard } from '../../../src/render/hud/title-card.js';

const calmed = {
  clearTime: 40,
  boss: { yielding: { phase: 'rest' }, def: { yields: { low: true } } },
};
// on the screen of his court: the line everybody stands on, and the top of the sun and of the end temple
const [FEET, SUN_TOP] = [184, 66];
// the purse's panel ends here
const PURSE_ENDS = 45;

describe('where a cleared road is summed up', () => {
  it('is the middle of the screen, on every road and at the start of one', () => {
    expect(clearLayout({ clearTime: 40, boss: { def: {} } }).card.x).toBe(VIEW_WIDTH / 2);
    expect(clearLayout({ clearTime: 0, boss: null }).summary).toMatchObject({ x: 88, width: 208 });
  });

  it.each(['All clear', 'Mission complete'])(
    'leaves the picture of one who stands there as stone free: %s',
    (text) => {
      const { card, summary } = clearLayout(calmed);
      const { letters, top, bottom } = layoutCard(text, card);
      const xs = letters.map(({ x }) => x);

      expect(top - card.outline).toBeGreaterThan(FEET);
      expect(bottom + card.outline).toBeLessThan(VIEW_HEIGHT);
      expect(Math.min(...xs) - card.outline).toBeGreaterThan(0);
      expect(Math.max(...xs) + card.scale * 3 + card.outline).toBeLessThan(VIEW_WIDTH);
      expect(summary.y).toBeGreaterThan(PURSE_ENDS);
      expect(summary.y + summary.height).toBeLessThan(SUN_TOP);
    },
  );
});
