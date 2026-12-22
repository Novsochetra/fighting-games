import { AIRCRAFT } from '../data/aircraft.js';
import { BOT_NAMES } from '../data/rules.js';

const FIRST_BOT = 11;

const isBot = (id) => id >= FIRST_BOT;

const planBot = (id) => ({
  id,
  name: BOT_NAMES[(id - FIRST_BOT) % BOT_NAMES.length],
  look: (id * 2 + 1) % AIRCRAFT.length,
});

function controlOf(id, { state, you }) {
  if (id === you) {
    return 'you';
  }

  return isBot(id) && state.maker === you ? 'bot' : 'far';
}

export function seatPlan(state, you) {
  const people = state.pilots.map(({ id, name, look }) => ({ id, name, look }));
  const bots = Object.keys(state.tally).map(Number).filter(isBot).map(planBot);

  return [...people, ...bots].map((seat) => ({
    ...seat,
    control: controlOf(seat.id, { state, you }),
  }));
}
