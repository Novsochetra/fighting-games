import { lobBoulder } from '../hazards/boulders.js';
import { snatchLoot } from '../items/loot-carry.js';
import { KHLA_CUES } from './khla.js';

// the Boulder Thrower's rock leaves his hands at the top of the throw (roller.png attack 8), in his
// own units (body-point.js), a little more than half a boulder of the Rust Colossus
export const ROCK = { release: { ahead: 19, up: 23 }, size: 0.55, damage: 8, look: 'stone' };

const atStrike = (field) => (move, time) => Boolean(move[field]) && time === move.startup;

// the beats of Phnom Kulen's tiger and raiders, read with the other bosses' in move-cues.js
export const KULEN_CUES = [
  ...KHLA_CUES,
  [atStrike('heave'), (game, fighter) => lobBoulder(game, fighter, ROCK)],
  [atStrike('steal'), snatchLoot],
];
