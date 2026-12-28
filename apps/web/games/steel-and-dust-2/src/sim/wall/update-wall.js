import { pendingAmbushes } from '../stage/ambush.js';
import { currentZone } from '../stage/mission.js';
import { leaveFight } from './going-home.js';

// a breath between the last raider's fall and the soldiers' lowering their arms
const PEACE_AFTER = 40;
const AT_EASE = new Set(['idle', 'walk']);

const isStanding = ({ side, state }) => side === 'enemy' && state !== 'ko';

function onlySoldiersLeft(game) {
  const { stage } = game;
  const zone = currentZone(game);
  if (!zone?.soldiersGoHome || stage.waveIndex < zone.waves.length - 1) {
    return false;
  }

  const standing = game.fighters.filter(isStanding);
  const allStone = standing.length > 0 && standing.every(({ def }) => def.goesHome);

  return allStone && !stage.spawnQueue.length && !pendingAmbushes(game);
}

function sendHome(game) {
  for (const soldier of game.fighters) {
    if (isStanding(soldier) && AT_EASE.has(soldier.state) && !soldier.airborne) {
      leaveFight(game, soldier);
    }
  }
}

export function updateWallPlaces(game) {
  if (!game.wallPlaces?.length || !game.arena) {
    return;
  }

  game.wallPeace = onlySoldiersLeft(game) ? (game.wallPeace ?? 0) + 1 : 0;
  if (game.wallPeace > PEACE_AFTER) {
    sendHome(game);
  }
}
