import { GROUND_Y } from '../../config.js';

// a zone's own light, laid on the world (`lights`): `cone`s of daylight falling through a hole from
// `topRise` to `floorRise` at `at`, and `wash`es of one colour over [from, to] between two rises,
// strongest at `alpha` (and `alphaTo` at their right end, `litAlpha` while the zone's exit waits); a
// `shade` is placed as a wash is, but lies on the laid stone alone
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
// so is a `pool` of warm light, `size` 'small', 'middle' or 'large', on a road that lights its own (`eclipse`)
function placeGlow(left, light) {
  return { ...light, x: left + light.at, y: GROUND_Y - light.rise };
}

// a `lamp` lights the stone round it as far as its `reach`, and the floor `floorRise` under it, if any
function placeLamp(left, light) {
  const { at, rise, floorRise = null } = light;
  const floor = floorRise === null ? null : GROUND_Y - floorRise;

  return { ...light, x: left + at, y: GROUND_Y - rise, floor };
}

const PLACE = { cone: placeCone, glow: placeGlow, pool: placeGlow, lamp: placeLamp };

export function layoutZoneLights(lights, left) {
  return lights.map((light) => (PLACE[light.kind] ?? placeWash)(left, light));
}
