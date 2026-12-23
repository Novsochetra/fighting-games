import { AP_HAIR } from '../../data/ap.js';
import { heroesOf } from '../coop/heroes.js';
import { groundAt } from '../stage/terrain.js';

const isHersToFeel = ({ target }) => Boolean(target.def?.floats);

// a hero's own blade, swung with both feet on the ground. An ultimate finds her wherever she is, and
// so does what a hero has sent on or called up
const isFromGround = (game, { attacker, move }) =>
  !attacker.airborne && !move.ultimate && heroesOf(game).includes(attacker);

// how much of a blow she feels: all of it when it finds her face, as it does from a jump or once she
// is low, and less when it only parts her hair
export function hairShare(game, hit) {
  if (!isHersToFeel(hit) || !isFromGround(game, hit)) {
    return 1;
  }

  const { target } = hit;
  const height = groundAt(game.terrain, target.x) - target.y;

  return height > AP_HAIR.low ? AP_HAIR.share : 1;
}
