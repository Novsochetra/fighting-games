import { stepGifts } from './ride-gifts.js';
import { stepSack } from './ride-sack.js';
import { stepSwing } from './ride-swing.js';

const ASKS = ['jams', 'driftOver', 'rests', 'gifts', 'swings', 'guards'];

export function rideActs(exit) {
  const asked = ASKS.filter((name) => exit[name]).map((name) => [name, exit[name]]);

  return { ...Object.fromEntries(asked), ...(exit.sack && { sack: { ...exit.sack } }) };
}

export function stepActs(game, ride) {
  stepSack(game, ride);
  stepGifts(game, ride);
  stepSwing(game, ride);
}
