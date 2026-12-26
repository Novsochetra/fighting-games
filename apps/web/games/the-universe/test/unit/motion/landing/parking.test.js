import { describe, expect, it } from 'vitest';
import { Vector3 } from '../../../../src/vendor/three/three.module.min.js';
import { hatchPlace, parkingPlace } from '../../../../src/motion/landing/parking.js';

const RADIUS = 1600;
const SITE = new Vector3(0, 1, 0);
const LOOK = new Vector3(0, 0, -1);

describe('the ship beside the astronaut', () => {
  const { aim, face } = parkingPlace(SITE, { look: LOOK, radius: RADIUS });

  it('stands ahead of them and a little aside, with its side to them', () => {
    const place = aim.clone().multiplyScalar(RADIUS);

    expect(place.dot(LOOK)).toBeCloseTo(9, 1);
    expect(place.x).toBeCloseTo(6, 1);
    expect(face.dot(LOOK)).toBeCloseTo(0);
  });

  it('lets them out under its hull, on their side', () => {
    const ship = aim.clone().multiplyScalar(RADIUS);
    const stand = SITE.clone().multiplyScalar(RADIUS);
    const hatch = hatchPlace(ship, stand);

    expect(hatch.distanceTo(ship)).toBeLessThan(2.5);
    expect(hatch.distanceTo(stand)).toBeLessThan(ship.distanceTo(stand) - 2);
  });
});
