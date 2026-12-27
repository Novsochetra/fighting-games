import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';
import { freeSpot, heldInView, isFree } from '../../../../src/render/hud/word-spots.js';
import { HUD_BOTTOM } from '../../../../src/render/hud/top-bar.js';

const box = (left, top, more) => ({ left, top, width: 30, height: 10, ...more });

describe('what is written over the fight', () => {
  it.each([
    ['the left edge', box(-12, 100)],
    ['the right edge', box(VIEW_WIDTH - 10, 100)],
    ['the panels', box(100, 12)],
    ['the foot of the picture', box(100, VIEW_HEIGHT - 3)],
  ])('stands whole inside the view, 4 px in from %s', (_, at) => {
    const { left, top, width, height } = heldInView(at);

    expect(left).toBeGreaterThanOrEqual(4);
    expect(left + width).toBeLessThanOrEqual(VIEW_WIDTH - 4);
    expect(top).toBeGreaterThanOrEqual(HUD_BOTTOM + 4);
    expect(top + height).toBeLessThanOrEqual(VIEW_HEIGHT - 4);
  });

  it('stands on whole pixels', () => {
    expect(heldInView(box(100.4, 80.6))).toMatchObject({ left: 100, top: 81 });
  });

  it('stays where it is with nothing on it', () => {
    expect(freeSpot(box(100, 100), [box(160, 100)])).toMatchObject({ left: 100, top: 100 });
  });

  it('goes over what is there, or beside it where that is nearer', () => {
    const over = freeSpot(box(100, 100), [box(100, 98)]);
    const beside = freeSpot(box(100, 100), [box(120, 60, { height: 80 })]);

    expect(over.left).toBe(100);
    expect(over.top).toBeLessThan(88);
    expect(beside.left + 30).toBeLessThan(120);
  });

  it('finds no place in a sky that is full', () => {
    const everywhere = { left: 0, top: 0, width: VIEW_WIDTH, height: VIEW_HEIGHT };

    expect(isFree(box(100, 100), [everywhere])).toBe(false);
    expect(freeSpot(box(100, 100), [everywhere])).toBeNull();
  });
});
