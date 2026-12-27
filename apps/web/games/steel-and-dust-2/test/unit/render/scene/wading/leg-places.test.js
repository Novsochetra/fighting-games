import { describe, expect, it } from 'vitest';
import { BOAT_KINDS } from '../../../../../src/data/boats.js';
import { legsOf } from '../../../../../src/render/scene/wading/leg-places.js';

const { gait } = BOAT_KINDS.elephant;
const CYCLE = gait.frames * gait.stride;
const bullAt = (way) => ({ kind: 'elephant', x: 1000 + way, way, moving: true });

describe('the legs of a bull that wades', () => {
  it('keep to one spot of the water while they are down', () => {
    const spots = Array.from({ length: 20 }, (_, i) => legsOf(bullAt(i * 0.4), gait, 0)[0]);
    const down = spots.filter(({ isDown }) => isDown);

    expect(down.length).toBeGreaterThan(5);
    for (const { x, ring } of down) {
      expect(x).toBeCloseTo(down[0].x);
      expect(ring).toBeCloseTo(x);
    }
  });

  it('go forward through it between two steps, and leave their ring where they stood', () => {
    const swinging = Array.from({ length: CYCLE }, (_, way) => legsOf(bullAt(way), gait, 0)[1]);
    const first = swinging.findIndex(
      ({ isDown }, i) => !isDown && swinging[i - 1]?.isDown === true,
    );
    const [before, after] = [swinging[first], swinging[first + 6]];

    expect(after.x).toBeGreaterThan(before.x + 6);
    expect(after.ring).toBeCloseTo(before.ring);
  });

  it('send out rings of their own time while he stands', () => {
    const standing = { ...bullAt(80), moving: false };
    const ages = legsOf(standing, gait, 500).map(({ age }) => age);

    expect(new Set(ages).size).toBe(gait.falls.length);
    expect(legsOf(standing, gait, 530).map(({ age }) => age)).not.toEqual(ages);
  });
});
