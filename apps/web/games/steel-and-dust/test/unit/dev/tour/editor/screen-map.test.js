import { describe, expect, it } from 'vitest';

import {
  gameBox,
  inView,
  toOverlay,
  toWorld,
} from '../../../../../dev/tour/src/editor/screen-map.js';

const boxed = (left, top, width, height) => ({
  getBoundingClientRect: () => ({ left, top, width, height }),
});

describe('the game seen through the overlay', () => {
  it("finds the game's canvas inside its frame, in the overlay's pixels", () => {
    const box = gameBox(boxed(10, 20, 800, 500), boxed(10, 20, 800, 500), boxed(16, 4, 768, 432));

    expect(box).toEqual({ left: 16, top: 4, width: 768, height: 432, scale: 2 });
  });

  it('turns a point on the overlay into the world and a box in the world back onto it', () => {
    const box = { left: 16, top: 4, width: 768, height: 432, scale: 2 };
    const world = toWorld(box, 1408, { x: 216, y: 104 });

    expect(world).toEqual({ x: 1508, y: 50 });
    expect(toOverlay(box, 1408, { left: world.x, top: world.y, width: 8, height: 4 })).toEqual({
      left: 216,
      top: 104,
      width: 16,
      height: 8,
    });
  });

  it('knows what is in view', () => {
    expect(inView(1408, { left: 1400, width: 10 })).toBe(true);
    expect(inView(1408, { left: 1400, width: 8 })).toBe(false);
    expect(inView(1408, { left: 1408 + 384, width: 8 })).toBe(false);
  });
});
