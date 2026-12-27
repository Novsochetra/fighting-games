import { GROUND_Y } from '../../config.js';

// the places in a boss's zone he knows as his own, from its left wall and over the road: `perches`
// ([{ at, rise, high }]: a `high` one is out of every blow's reach), his `niche` ({ at, rise }) and
// `shelters`, the spans of the stones a hero stands behind, out of his swoop
const placeOf = ({ at, rise = 0, ...rest }, left) => ({
  ...rest,
  x: left + at,
  y: GROUND_Y - rise,
});

export function layoutBossPlaces({ perches, niche, shelters }, left) {
  return {
    ...(perches && { perches: perches.map((perch) => placeOf(perch, left)) }),
    ...(niche && { niche: placeOf(niche, left) }),
    ...(shelters && { shelters: shelters.map(([from, to]) => [left + from, left + to]) }),
  };
}
