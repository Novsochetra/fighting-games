import { isStone } from '../bosses/stone.js';
import { isOutOfReach } from '../combat/boxes.js';

const AIM_RANGE = 120;
const AIM_HEIGHT = 60;

// nothing turns the hero to a lion that is stone, which no blow hurts
function canBeAimedAt(fighter) {
  return (
    fighter.side === 'enemy' &&
    fighter.state !== 'ko' &&
    !fighter.removed &&
    !fighter.entering &&
    !isStone(fighter)
  );
}

// one who floats is in his aim however high she hangs, but not while her light is out
const isLevelWith = (player, enemy) =>
  enemy.def.floats ? !isOutOfReach(enemy) : Math.abs(enemy.y - player.y) < AIM_HEIGHT;

export function autoFace(game, player) {
  if (!game.settings.aim) {
    return;
  }

  let best = null;
  let bestDistance = 1e9;
  for (const enemy of game.fighters) {
    if (!canBeAimedAt(enemy)) {
      continue;
    }

    const distance = Math.abs(enemy.x - player.x);
    if (distance < bestDistance && distance < AIM_RANGE && isLevelWith(player, enemy)) {
      bestDistance = distance;
      best = enemy;
    }
  }

  if (best && Math.abs(best.x - player.x) > 3) {
    player.facing = best.x > player.x ? 1 : -1;
  }
}
