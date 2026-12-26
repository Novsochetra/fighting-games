import { startMove } from '../fighters/actions.js';

const swingOut = (game, target) => {
  if (target.state !== 'attack' && target.def.attackMove) {
    startMove(game, target, target.def.attackMove);
  }
};

// on a ride's short deck a shield held up for good stops the fight, so after `guards` blows in a row its
// bearer swings. Gives how many this guard has turned, or null where no ride asks
export function countGuard(game, target) {
  const most = game.stage.exit?.guards;
  if (!most) {
    return null;
  }

  const { hp, turned = 0 } = target.deckGuard ?? {};
  target.deckGuard = { hp: target.hp, turned: hp === target.hp ? turned + 1 : 1 };
  if (target.deckGuard.turned === most) {
    swingOut(game, target);
  }

  return target.deckGuard.turned;
}
