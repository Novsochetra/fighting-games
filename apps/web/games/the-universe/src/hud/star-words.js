import { leftover, starKind } from '../sim/galaxy.js';
import { countOf } from '../sim/plan.js';
import { isAlone } from '../sim/star-fate.js';

const many = (count, noun) => `${count} ${noun}${count === 1 ? '' : 's'}`;

export function familyWords(system) {
  if (isAlone(system)) {
    return 'no planets';
  }

  const { planets, moons } = countOf(system);

  return moons ? `${many(planets, 'planet')} and ${many(moons, 'moon')}` : many(planets, 'planet');
}

export function arrivalWords(system, living) {
  if (isAlone(system)) {
    return 'A star alone, with no planets';
  }

  return `${familyWords(system)}, ${living ? `${living} with life` : 'no life right now'}`;
}

export function flightWords(star, isWarping) {
  if (isAlone(star)) {
    return `Flying to ${star.name}`;
  }

  return isWarping
    ? `Flying to ${star.name}. Its planets take shape on the way`
    : `The planets of ${star.name} take shape as you fly`;
}

export function placeWords(star, system) {
  return isAlone(system) ? star.name : `${star.name} system`;
}

export function deathWords(star, system) {
  const family = isAlone(star) ? 'It never had planets.' : `${familyWords(system)} once.`;

  return `${leftover(star)}, all that is left of a ${starKind(star).toLowerCase()}. ${family}`;
}

export function visitWords(star, { isHere, visit }) {
  if (isHere) {
    return 'You are here';
  }

  if (!visit) {
    return 'Nobody has been there';
  }

  return isAlone(star) ? 'Visited' : `Visited, ${visit.living} with life`;
}

export const backWords = (star) => (isAlone(star) ? 'Back to the star' : 'Back to the planets');
export const newbornWords = (star) => (isAlone(star) ? 'Newborn star' : 'Newborn planets');
