import { describe, expect, it } from 'vitest';
import { createLag } from '../../../src/cameras/follow.js';
import { chasePose, cockpitPose, topPose } from '../../../src/cameras/poses.js';
import { dot, subtract } from '../../../src/lib/vectors.js';
import { drawnSpot } from '../../../src/sim/jet.js';
import { flatLand } from '../../support/land.js';
import { seatAt } from '../../support/pilots.js';

const AHEAD = { x: 0, y: 0 };
const RIGHT = { x: 0.4, y: 0 };
const UP = { x: 0, y: -0.3 };

const seat = seatAt(1);
const lag = createLag(seat.jet);

const posedBy = (pose, look, portrait = false) =>
  pose(seat, lag, { terrain: flatLand(), portrait, look });

const placeInView = ({ eye, axes }) =>
  axes.map((axis) => dot(subtract(drawnSpot(seat.jet), eye), axis));

describe('looking round', () => {
  it('circles the jet from behind it, which stays where it is on the screen', () => {
    const [ahead, right] = [AHEAD, RIGHT].map((look) => posedBy(chasePose, look));

    expect(right.axes[2][0]).toBeGreaterThan(ahead.axes[2][0] + 0.5);
    placeInView(right).forEach((place, i) => {
      expect(place).toBeCloseTo(placeInView(ahead)[i]);
    });
  });

  it('turns the pilot’s head in the cockpit, and moves the seat nowhere', () => {
    const [ahead, right, up] = [AHEAD, RIGHT, UP].map((look) => posedBy(cockpitPose, look));

    expect(right.axes[2][0]).toBeGreaterThan(0.8);
    expect(up.axes[2][1]).toBeGreaterThan(0.5);
    expect(right.eye).toEqual(ahead.eye);
  });

  it('pulls the land along with the finger from above', () => {
    const [ahead, right] = [AHEAD, RIGHT].map((look) => posedBy(topPose, look));

    expect(right.eye[0]).toBeLessThan(ahead.eye[0] - 50);
    expect(right.axes).toEqual(ahead.axes);
  });

  it('opens the view up on a phone held upright, with the jet over the thumbs', () => {
    for (const pose of [chasePose, cockpitPose, topPose]) {
      const [wide, upright] = [false, true].map((portrait) => posedBy(pose, AHEAD, portrait));

      expect(upright.view).toBeGreaterThan(wide.view);
      expect(upright.shift).toBeLessThan(wide.shift);
    }
  });
});
