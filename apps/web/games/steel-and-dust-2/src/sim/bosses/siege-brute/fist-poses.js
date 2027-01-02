import { HAMMER } from '../../../data/enemies/siege-brute-beats.js';
import { shareOf } from './duel.js';
import { atRest } from './stand.js';

const LIFTS = 6;
// a step nearer than this is no step: he only leans into the blow
const SHUFFLES = 16;
// how much of the floor goes by under each picture of his step
const LONG = 24;
const PRESSES = 3;
const PULLS = 18;
const STANDS = 27;

export function afterBlow(duel, since) {
  if (since >= STANDS) {
    return atRest(duel);
  }

  if (since >= PULLS) {
    return ['swing', 3];
  }

  return since < PRESSES ? ['fist', 1] : ['swing', 2];
}

function stepPose({ from, to, age }) {
  const far = Math.abs(to - from);
  const gone = far * shareOf({ age }, HAMMER.lock, HAMMER.lands);

  return far < SHUFFLES || gone < 1 ? ['fist', 0] : ['stride', (Math.floor(gone / LONG) + 1) % 2];
}

export function hammerPose(duel, act) {
  const { age } = act;
  if (age < HAMMER.up) {
    return atRest(duel);
  }

  if (age < HAMMER.up + LIFTS) {
    return ['swing', 0];
  }

  if (age < HAMMER.lock) {
    return ['fist', 0];
  }

  if (age < HAMMER.swings) {
    return stepPose(act);
  }

  return age < HAMMER.lands ? ['swing', 1] : afterBlow(duel, age - HAMMER.lands);
}
