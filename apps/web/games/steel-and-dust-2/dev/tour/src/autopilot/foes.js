import { VIEW_WIDTH } from '../../../../src/config.js';
import { knockOut } from '../../../../src/sim/combat/knock-out.js';
import { isOneDeckLake } from './on-deck.js';

const SCREEN_MARGIN = 8;

function onScreen(game, fighter) {
  const left = game.camera.x - SCREEN_MARGIN;

  return fighter.x >= left && fighter.x <= left + VIEW_WIDTH + SCREEN_MARGIN * 2;
}

export function standingFoes(game) {
  return game.fighters.filter(
    (fighter) => fighter.side === 'enemy' && fighter.state !== 'ko' && onScreen(game, fighter),
  );
}

// where the hero has one deck to stand on, a raider still coming up on his boat is met when he is alongside
const isOutOfReach = ({ player, terrain }, { aboard }) =>
  Boolean(aboard) && isOneDeckLake(terrain, player.x);

export function nearestFoe(game) {
  const heroX = game.player.x;
  let best = null;
  for (const foe of standingFoes(game).filter((one) => !isOutOfReach(game, one))) {
    if (!best || Math.abs(foe.x - heroX) < Math.abs(best.x - heroX)) {
      best = foe;
    }
  }

  return best;
}

export function foesHealth(game) {
  return standingFoes(game).reduce((sum, foe) => sum + Math.max(0, foe.hp), 0);
}

// a fight the autopilot cannot win (a raider on a ledge it cannot reach) ends the way a won one
// does, so the waves and the zone go on as in play
export function knockOutFoes(game) {
  const heroX = game.player.x;
  for (const foe of standingFoes(game)) {
    foe.hp = 0;
    knockOut(game, foe, Math.sign(foe.x - heroX) || 1);
  }
}
