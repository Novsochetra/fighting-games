import { BOAT_KINDS } from '../../data/boats.js';
import { ridesBoat } from './boat-motion.js';

// the boat under a fighter that takes him along in the air too (`carriesAir`), or null: a hop straight up
// off one comes down where it began on its deck
export const airBoatUnder = ({ boats = [] }, fighter) =>
  boats.find((boat) => BOAT_KINDS[boat.kind]?.carriesAir && ridesBoat(boat, fighter)) ?? null;
