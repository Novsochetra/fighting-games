const spotsOf = ({ ambush, spots }) => (ambush === 'surface' && spots) || [];

// a road's own reeds (`reedLook`) stand in turn along it, so that no two of one basin are alike
export function reedShape({ zones }, x) {
  const all = zones.flatMap(({ waves }) => waves.flatMap(spotsOf));

  return Math.max(0, all.indexOf(x));
}

// on such a road one reed stands in a basin until its wave is called: the others come up out of the
// water with their divers under them
export function reedsShown({ reedLook }, wave) {
  const spots = spotsOf(wave);

  return reedLook ? spots.slice(0, 1) : spots;
}

export const comesUpLate = (mission, wave, x) =>
  Boolean(mission.reedLook) && !reedsShown(mission, wave).includes(x);
