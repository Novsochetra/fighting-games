import { Vector3 } from '../../vendor/three/three.module.min.js';

const AHEAD = 9;
const ASIDE = 6;
const HATCH = 2.2;

export function parkingPlace(site, { look, radius }) {
  const side = new Vector3().crossVectors(look, site).normalize();
  const aim = site
    .clone()
    .multiplyScalar(radius)
    .addScaledVector(look, AHEAD)
    .addScaledVector(side, ASIDE)
    .normalize();

  return { aim, face: side.negate() };
}

// under the hull nobody sees the astronaut appear
export const hatchPlace = (ship, stand) =>
  ship.clone().addScaledVector(stand.clone().sub(ship).normalize(), HATCH);
