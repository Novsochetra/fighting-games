import { BOAT_KINDS } from '../../data/boats.js';
import { ridesBoat } from '../../sim/hazards/boat-motion.js';

const isInside = (boat, fighter) =>
  Boolean(boat.raiders && BOAT_KINDS[boat.kind].inside) &&
  fighter.side === 'enemy' &&
  ridesBoat(boat, fighter);

export const ridersInside = (game, boat) =>
  (game.fighters ?? []).filter((fighter) => isInside(boat, fighter));

// a raider in a canoe is drawn with it, before its hull and in its lane beyond the convoy, so he
// stands in it and behind the rafts, and not again among the fighters on the road
export const isDrawnInBoat = (game, fighter) =>
  (game.boats ?? []).some((boat) => isInside(boat, fighter));
