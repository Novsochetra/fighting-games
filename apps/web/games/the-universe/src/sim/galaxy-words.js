import { SHAPES } from './galaxy.js';
import { APPROACH, historyOf } from './galaxy-history.js';

const crashEvents = ({ crash }) =>
  crash
    ? [
        { t: crash.time - APPROACH, kind: 'air', text: `${crash.guest} galaxy falls toward it` },
        { t: crash.time, kind: 'fire', text: `It crashes into ${crash.guest} galaxy` },
        { t: crash.time + 60, kind: 'end', text: 'The black hole in its core lights up' },
      ]
    : [];

export function eventsOf(galaxy, history = historyOf(galaxy)) {
  const events = [
    { t: history.born, kind: 'sea', text: `${galaxy.name} galaxy gathers from gas` },
    { t: Math.round(history.born + history.settles), kind: 'plant', text: 'It has its full shape' },
    ...history.meals.map((time) => ({ t: time, kind: 'hit', text: 'It swallows a small galaxy' })),
    ...crashEvents(history),
  ];

  return events.sort((one, other) => one.t - other.t);
}

const STAGES = [
  [({ exists }) => !exists, 'Only gas so far'],
  [({ guest }) => guest, 'About to crash'],
  [({ quasar, crashed }) => crashed && quasar > 0.3, 'Two galaxies becoming one'],
  [({ order }) => order < 0.6, 'Young and ragged'],
  [({ blue }) => blue > 0.45, 'Full of newborn stars'],
  [({ blue }) => blue > 0.12, 'Calm'],
  [() => true, 'Old and red'],
];

export const stageOf = (state) => STAGES.find(([fits]) => fits(state))[1];

export const eventsBetween = (galaxy, from, to) =>
  eventsOf(galaxy).filter((event) => event.t > from && event.t <= to);

const birthsOf = ({ newStars }) =>
  newStars < 1 ? 'almost no new stars' : `${Math.round(newStars)} new stars a year`;

export function describeGalaxy(state) {
  const stars = `${Math.max(1, Math.round(state.stars))} billion stars`;
  const quasar = state.quasar > 0.3 ? ', and a burning quasar core' : '';
  const guest = state.guest ? `. ${state.guest.name} galaxy is falling toward it` : '';

  return `${SHAPES[state.type]}. ${stageOf(state)}. ${stars}, ${birthsOf(state)}${quasar}${guest}`;
}
