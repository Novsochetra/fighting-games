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

// a lamp's own `glow`, a picture of the road's dressing (`piece`) centred on `at`, its middle row
// on `rise`, laid over the washes so a lantern's pool lies on the dark
function placeGlow(left, light) {
  return { ...light, x: left + light.at, y: GROUND_Y - light.rise };
}

const PLACE = { cone: placeCone, glow: placeGlow };

export function layoutZoneLights(lights, left) {
  return lights.map((light) => (PLACE[light.kind] ?? placeWash)(left, light));
}
