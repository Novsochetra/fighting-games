import { leftover, starEnd, starKind, starState } from '../../sim/galaxy.js';
import { isAlone } from '../../sim/star-fate.js';
import { countOf } from '../../sim/plan.js';
import { farWords, spanWords } from '../measures.js';

const NEVER = 1e8;

function timeFacts(star, state, now) {
  if (state === 'forming') {
    return [{ name: 'Lights up in', value: spanWords(star.born - now) }];
  }

  const age = { name: 'Age', value: spanWords(now - star.born) };
  if (state === 'dead') {
    return [age];
  }

  const end = starEnd(star);
  const left = end - now;

  return [
    { ...age, share: end > NEVER ? undefined : (now - star.born) / (end - star.born) },
    { name: 'Time left', value: left > NEVER ? 'Almost no end' : spanWords(left) },
  ];
}

function familyFacts(star, system) {
  if (isAlone(star)) {
    return [{ name: 'Planets', value: 'None' }];
  }

  const { planets, moons } = countOf(system);

  return [
    { name: 'Planets', value: String(planets) },
    { name: 'Moons', value: String(moons) },
  ];
}

function kindOf(star, state) {
  if (state === 'dead') {
    return `${leftover(star)}, once a ${starKind(star).toLowerCase()}`;
  }

  return (
    { forming: `${starKind(star)}, still forming`, new: `Newborn ${starKind(star).toLowerCase()}` }[
      state
    ] ?? starKind(star)
  );
}

export function starInfo(star, { system, now, story, distance }) {
  const state = starState(star, now);

  return {
    title: star.name,
    kind: kindOf(star, state),
    story,
    facts: [
      ...timeFacts(star, state, now),
      { name: 'Weight', value: `${star.mass} × Sun` },
      ...familyFacts(star, system),
      ...(distance > 0 ? [{ name: 'Distance', value: farWords(distance) }] : []),
    ],
  };
}
