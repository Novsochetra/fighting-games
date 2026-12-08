import { GROUND_Y } from '../../config.js';

// a zone's own light, laid on the world (`lights`): `cone`s of daylight falling through a hole from
// `topRise` to `floorRise` at `at`, and `wash`es of one colour over [from, to] between two rises,
// strongest at `alpha` (and `alphaTo` at their right end, `litAlpha` while the zone's exit waits)
function placeCone(left, light) {
  return {
    ...light,
    x: left + light.at,
    top: GROUND_Y - light.topRise,
    floor: GROUND_Y - light.floorRise,
  };
}

function placeWash(left, light) {
  return {
    ...light,
    from: left + light.from,
    to: left + light.to,
    top: GROUND_Y - (light.topRise ?? 216),
    bottom: GROUND_Y - (light.bottomRise ?? -32),
  };
}

export function layoutZoneLights(lights, left) {
  return lights.map((light) =>
    light.kind === 'cone' ? placeCone(left, light) : placeWash(left, light),
  );
}
