import { eraAt } from './dawn-story.js';
import { STAGES } from './life.js';

const PLANETS_BORN = 1000;
const STAR_EXPLODES = 820;

function planetEra({ kind, stage, magma }, starIsDead) {
  if (kind === 'gas') {
    return 'Gas giant';
  }

  if (starIsDead && !stage) {
    return 'Frozen in the dark';
  }

  return magma > 0.2 ? 'Molten world' : STAGES[stage];
}

function systemEra({ starIsDead, starSwell, starIsAlone }) {
  if (starIsDead) {
    return 'After the star';
  }

  if (starSwell > 0.1) {
    return 'The star is dying';
  }

  return starIsAlone ? 'A star alone' : 'Age of planets';
}

function eraHere(place) {
  const { now, isFirstStar, captions, planet, starIsDead } = place;
  if (!isFirstStar && now < STAR_EXPLODES) {
    return 'An old star is dying';
  }

  if (now < PLANETS_BORN) {
    return eraAt(captions, now);
  }

  return planet ? planetEra(planet, starIsDead) : systemEra(place);
}

export function eraText(place) {
  if (!place.isOnMap) {
    return eraHere(place);
  }

  return place.showsGalaxy ? 'The life of a galaxy' : 'Stars are being born';
}
