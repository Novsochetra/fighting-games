import { GONG } from '../../../data/gong-bearer.js';
import { randomBetween } from '../../../lib/math.js';
import { startMove } from '../../fighters/actions.js';
import { screenEdges } from '../../fighters/arena-bounds.js';
import { isReady, thinkMelee } from './melee.js';
import { standStill } from './movement.js';

const onScreen = (game, fighter) => {
  const { left, right } = screenEdges(game);

  return fighter.x > left + 16 && fighter.x < right - 16;
};

const anotherBeats = (game) => game.fighters.some((fighter) => fighter.move?.id === 'gongBeat');

// the clock to his next beating starts when he first looks for the hero
function dueToBeat(game, fighter) {
  fighter.ai.beatAt ??= game.tickCount + randomBetween(...GONG.firstWait);

  return game.tickCount >= fighter.ai.beatAt && fighter.ai.cooldown <= 0;
}

function tryBeat(game, fighter, { distance, playerDown }) {
  const inReach = distance >= GONG.beatFrom && distance <= GONG.beatTo;
  if (playerDown || !inReach || !dueToBeat(game, fighter)) {
    return false;
  }

  if (!onScreen(game, fighter) || anotherBeats(game)) {
    return false;
  }

  standStill(fighter);
  startMove(game, fighter, 'gongBeat');
  fighter.ai.beatAt = game.tickCount + Math.round(randomBetween(...GONG.wait));

  return true;
}

function tryShove(game, fighter, { distance, playerDown }) {
  const close = distance <= GONG.shoveReach && isReady(game, fighter, playerDown);
  if (!close || Math.random() >= GONG.shoveChance) {
    return false;
  }

  startMove(game, fighter, 'gongShove');

  return true;
}

export function thinkGongBearer(game, fighter, situation) {
  if (tryBeat(game, fighter, situation) || tryShove(game, fighter, situation)) {
    return;
  }

  thinkMelee(game, fighter, situation);
}
