import { takeToken } from '../../fighters/tokens.js';
import { missionOf } from '../../stage/mission.js';

const stillToCome = ({ stage, projectiles }) =>
  stage.spawnQueue.length > 0 || projectiles.some(({ kind }) => kind === 'lurker');

const isLast = (game, raider) =>
  !stillToCome(game) &&
  game.fighters.every(
    (other) => other === raider || other.side !== raider.side || other.state === 'ko',
  );

// on a road that asks (`crew.lastWaits`) the last of a wave does not stall the fight behind his board:
// he closes on the hero and swings, which bares him, after so many ticks at most
export function comeOutLast(game, raider, playerDown) {
  const waits = missionOf(game).crew?.lastWaits;
  const { ai, def } = raider;
  ai.comesOut = Boolean(waits && def.shield && isLast(game, raider));
  if (!ai.comesOut) {
    return;
  }

  ai.cooldown = Math.min(ai.cooldown, waits);
  ai.spacing = def.range - 4;
  if (!raider.hasToken && ai.cooldown <= 0 && !playerDown) {
    takeToken(game, raider);
  }
}
