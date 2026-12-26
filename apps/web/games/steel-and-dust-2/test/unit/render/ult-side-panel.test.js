import { describe, expect, it } from 'vitest';
import { VIEW_HEIGHT } from '../../../src/config.js';
import { PANEL, panelIn, panelRows } from '../../../src/render/overlays/ult-side-panel.js';

describe("the face down the side of the screen as Break Spin's ultimate starts", () => {
  it('covers the screen from top to bottom, leaning in one pixel a row', () => {
    const rows = panelRows();
    expect(rows[0]).toMatchObject({ y: 0, width: PANEL.top });
    expect(rows.at(-1).width).toBe(PANEL.bottom + 1);
    expect(rows.at(-1).y + rows.at(-1).height).toBe(VIEW_HEIGHT);
    rows.slice(1).forEach((row, i) => expect(row.y).toBe(rows[i].y + rows[i].height));
  });

  it('slides in, stays and slides out again', () => {
    const length = 54;
    expect(panelIn({ since: 0, length })).toBeLessThan(0.5);
    expect(panelIn({ since: 20, length })).toBe(1);
    expect(panelIn({ since: length, length })).toBe(0);
  });
});
