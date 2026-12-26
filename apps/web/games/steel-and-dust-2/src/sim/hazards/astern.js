import { BOAT_DECK_Y, BOAT_KINDS, RAIDER_LANE } from '../../data/boats.js';
import { ridesBoat } from './boat-motion.js';

// a boat come up from astern keeps to a row further off until it is past the deck, and swings down to
// its berth; its crew go down with it
export function keepRow(game, boat, gap) {
  const { astern } = BOAT_KINDS[boat.kind];
  if (!astern) {
    return;
  }

  const y = BOAT_DECK_Y - RAIDER_LANE - Math.round(astern.row * Math.min(1, gap / astern.over));
  for (const raider of boat.raiders.filter((fighter) => ridesBoat(boat, fighter))) {
    raider.y = y;
  }

  boat.y = y;
}
