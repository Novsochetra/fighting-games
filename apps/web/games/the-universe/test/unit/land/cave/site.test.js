import { describe, expect, it } from 'vitest';
import { coverOver, makeSite } from '../../../../src/land/cave/site.js';

const RADIUS = 1000;
const site = (land) => makeSite({ at: [0, 1, 0], top: RADIUS, radius: RADIUS, land });

describe('the flat map of a cave', () => {
  it('reads back the place it gave', () => {
    const map = site(() => RADIUS);
    const back = map.readPlace(map.place(30, -40, -12));
    expect(back.x).toBeCloseTo(30, 6);
    expect(back.y).toBeCloseTo(-40, 6);
    expect(back.high).toBeCloseTo(-12, 6);
  });

  it('finds the thinnest rock over a room, also at its side', () => {
    const room = { x: 0, y: 0, wide: 20, tall: 10 };
    const slope = site((aim) => RADIUS + aim[0] * RADIUS);
    expect(
      coverOver(
        site(() => RADIUS),
        room,
      ),
    ).toBeCloseTo(-10, 6);
    expect(coverOver(slope, room)).toBeLessThan(-15);
  });
});
