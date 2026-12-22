import { describe, expect, it } from 'vitest';
import { layoutFor } from '../../../src/hud/cockpit-layout.js';
import { slidLayout, slideOf } from '../../../src/hud/cockpit-turn.js';

const SIGHT = { lens: [0.6, 1, 0], pixels: { width: 300, height: 480 } };
const PHONE = { isPhone: true, thumbs: 130 };

describe('the panel as the pilot looks round', () => {
  it('stays put for a pilot who looks ahead', () => {
    const { x, y } = slideOf({ x: 0, y: 0 }, SIGHT);

    expect(Math.hypot(x, y)).toBe(0);
  });

  it('slides off the other way, and down for a look up', () => {
    const { x, y } = slideOf({ x: 0.2, y: -0.1 }, SIGHT);

    expect(x).toBeLessThan(-100);
    expect(y).toBeGreaterThan(20);
  });

  it('takes its dials and its glass along', () => {
    const layout = layoutFor(SIGHT.pixels, PHONE);
    const slid = slidLayout(layout, { x: -40, y: 12 });

    expect(slid.middle).toBe(layout.middle - 40);
    expect(slid.left).toMatchObject({ x: layout.left.x - 40, y: layout.left.y + 12 });
    expect(slid.glass.top).toBe(layout.glass.top + 12);
  });

  it('stands over the thumbs on a phone held upright', () => {
    const above = layoutFor(SIGHT.pixels, PHONE).top;

    expect(above).toBe(layoutFor(SIGHT.pixels, { isPhone: true }).top - PHONE.thumbs);
  });
});
