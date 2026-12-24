import { SHAPES } from '../../sim/galaxy.js';
import { eventsOf, stageOf } from '../../sim/galaxy-words.js';
import { farWords, spanWords } from '../measures.js';

const BRIGHT_CORE = 0.3;

const starsWords = (billions) =>
  billions >= 1
    ? `${Math.round(billions)} billion`
    : `${Math.max(1, Math.round(billions * 1000))} million`;

function nextFact(galaxy, now) {
  const next = eventsOf(galaxy).find(({ t: time }) => time > now);

  return next ? [{ name: `In ${spanWords(next.t - now)}`, value: next.text }] : [];
}

export function galaxyInfo(galaxy, state, { now, distance }) {
  return {
    title: `${galaxy.name} galaxy`,
    kind: SHAPES[state.type],
    story: `${stageOf(state)}.`,
    facts: [
      { name: 'Stars', value: starsWords(state.stars) },
      {
        name: 'New stars',
        value: state.newStars < 1 ? 'Almost none' : `${Math.round(state.newStars)} a year`,
        share: state.blue,
      },
      { name: 'Core', value: state.quasar > BRIGHT_CORE ? 'Burning quasar' : 'Calm black hole' },
      { name: 'Width', value: farWords(galaxy.R * 2 * state.size) },
      { name: 'Age', value: spanWords(now - galaxy.born) },
      { name: 'Distance', value: distance > 0 ? farWords(distance) : 'You are in it' },
      ...nextFact(galaxy, now),
    ],
  };
}
