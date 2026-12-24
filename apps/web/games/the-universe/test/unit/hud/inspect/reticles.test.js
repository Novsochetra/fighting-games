import { describe, expect, it } from 'vitest';
import { boxesOf, hasRoomForTag, liftOver, tagBox } from '../../../../src/hud/inspect/reticles.js';

const SCREEN = { w: 1440, h: 860 };
const seenAt = (y, radius, isPicked = true) => ({
  target: { name: 'Orth' },
  place: { x: 700, y, radius },
  isPicked,
  isNamed: true,
});

describe('the name of a framed thing', () => {
  it('stands below a picked one and above one pointed at, so two never meet', () => {
    const picked = tagBox(seenAt(400, 20));
    const hovered = tagBox(seenAt(400, 20, false));

    expect(picked.top).toBeGreaterThan(420);
    expect(hovered.top + hovered.height).toBeLessThan(380);
  });

  it('is left out where the buttons or the edge of the screen are', () => {
    expect(hasRoomForTag(seenAt(400, 20), SCREEN)).toBe(true);
    expect(hasRoomForTag(seenAt(430, 280), SCREEN)).toBe(false);
    expect(hasRoomForTag(seenAt(30, 20, false), SCREEN)).toBe(false);
  });

  it('keeps labels out of a small frame, and lifts a plate over it', () => {
    expect(boxesOf(seenAt(400, 20))).toHaveLength(2);
    expect(boxesOf(seenAt(400, 200))).toHaveLength(1);
    expect(boxesOf({ ...seenAt(400, 20), isNamed: false })).toEqual([]);
    expect(liftOver(seenAt(400, 20, false))).toBeGreaterThan(liftOver(seenAt(400, 20)));
  });
});
