import { MISSIONS } from '../../src/data/missions/index.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { stand } from './ride-game.js';
import { createTestGame, runTicks } from './test-game.js';

export const banteayChhmar = MISSIONS.find((one) => one.theme === 'banteayChhmar');
export const sanctuary = banteayChhmar.zones[banteayChhmar.zones.length - 1];

const LONGEST_WAIT = 3000;

// a boss who never comes fails the test instead of holding it for good
function runUntil(game, isSo) {
  for (let i = 0; i < LONGEST_WAIT; i++) {
    runTicks(game, 1);
    if (isSo()) {
      return;
    }
  }

  throw new Error('the Hive Titan never came to it');
}

export function meetHiveTitan({ partner = null } = {}) {
  const game = createTestGame();
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, banteayChhmar.index);
  startPlay(game);
  const zoneIndex = banteayChhmar.zones.length - 1;
  Object.assign(game.stage, { zoneIndex, waveIndex: -1, spawnQueue: [] });
  game.fighters = game.fighters.filter(({ side }) => side === 'player');
  game.camera.x = sanctuary.left;
  for (const hero of game.fighters) {
    stand(game, hero, sanctuary.at + 8);
  }

  runUntil(game, () => game.boss);

  return game;
}

export function duelWithHiveTitan(options = {}) {
  const game = meetHiveTitan(options);
  runUntil(game, () => game.boss.duel && game.boss.move?.id !== 'hiveTitanRise');

  return game;
}
