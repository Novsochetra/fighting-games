import { describe, expect, it } from 'vitest';
import { partShown } from '../../../../../dev/boss-lab/src/view/draw-screen.js';
import { VIEW_HEIGHT, VIEW_WIDTH } from '../../../../../src/config.js';

describe('the part of the screen that is shown', () => {
  it('is all of it when it is not zoomed', () => {
    const part = partShown({ zoom: 1, center: { x: 300, y: 20 } });
    expect(part).toEqual({ x: 0, y: 0, width: VIEW_WIDTH, height: VIEW_HEIGHT });
  });

  it('is round what is looked at', () => {
    const part = partShown({ zoom: 4, center: { x: 200, y: 100 } });
    expect(part.x + part.width / 2).toBeCloseTo(200, 0);
    expect(part.y + part.height / 2).toBeCloseTo(100, 0);
  });

  it('never goes over the edge of the picture', () => {
    const part = partShown({ zoom: 2, center: { x: 9000, y: -50 } });
    expect(part).toMatchObject({ x: VIEW_WIDTH / 2, y: 0 });
  });
});
