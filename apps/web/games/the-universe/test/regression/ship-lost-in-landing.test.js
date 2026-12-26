import { describe, expect, it } from 'vitest';
import { Vector3 } from '../../src/vendor/three/three.module.min.js';
import { framesOf, WAYS_DOWN } from '../support/landing-world.js';

const offCenter = ({ ship, camera }) => {
  const seen = ship.at.clone().sub(camera.pos).normalize();

  return seen.angleTo(new Vector3(0, 0, -1).applyQuaternion(camera.quat));
};

// the camera used to fall to the ground alone, with the ship thousands of meters away from it
describe.each(WAYS_DOWN)('a landing from %s', (_, way) => {
  it('keeps the ship close to the camera and in the picture', () => {
    framesOf(way).forEach((frame) => {
      expect(frame.camera.pos.distanceTo(frame.ship.at)).toBeLessThan(45);
      expect(offCenter(frame)).toBeLessThan(0.5);
    });
  });
});
