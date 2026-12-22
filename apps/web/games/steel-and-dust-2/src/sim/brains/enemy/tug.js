import { startMove } from '../../fighters/actions.js';
import { looseBlockOver } from '../../hazards/block-hook.js';

// closer than this to the brick, or with his back to it, he would bring it down on himself
const CLEAR = 26;

// a raider with a hook pulls loose brick down on a hero who stops under it, sooner than he fights
export function tryTug(game, raider, { playerDown }) {
  if (!raider.hasToken || raider.ai.cooldown > 0 || playerDown) {
    return false;
  }

  const block = looseBlockOver(game, raider);
  if (!block || (block.x - raider.x) * raider.facing < CLEAR) {
    return false;
  }

  startMove(game, raider, raider.def.tugMove);

  return true;
}
