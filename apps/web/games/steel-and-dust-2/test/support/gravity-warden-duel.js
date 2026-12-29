import { MISSIONS } from '../../src/data/missions/index.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { heroesOf } from '../../src/sim/coop/heroes.js';
import { startMove } from '../../src/sim/fighters/actions.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { stand } from './ride-game.js';
import { createTestGame, release, runTicks } from './test-game.js';

export const phnomBanan = MISSIONS.find((one) => one.theme === 'phnomBanan');
export const court = phnomBanan.zones[phnomBanan.zones.length - 1];

const LONGEST_WAIT = 2000;

// a boss who never comes fails the test instead of holding it for good
function runUntil(game, isSo) {
  for (let i = 0; i < LONGEST_WAIT; i++) {
    runTicks(game, 1);
    if (isSo()) {
      return;
    }
  }

  throw new Error('the Gravity Warden never came to it');
}

export function meetGravityWarden({ partner = null } = {}) {
  const game = createTestGame();
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, phnomBanan.index);
  startPlay(game);
  const zoneIndex = phnomBanan.zones.length - 1;
  Object.assign(game.stage, { zoneIndex, waveIndex: -1, spawnQueue: [] });
  game.fighters = game.fighters.filter(({ side }) => side === 'player');
  game.camera.x = court.left;
  for (const hero of game.fighters) {
    stand(game, hero, court.left + 192);
  }

  runUntil(game, () => game.boss);

  return game;
}

export function duelWithGravityWarden(options = {}) {
  const game = meetGravityWarden(options);
  runUntil(game, () => game.boss.duel && game.boss.move?.id !== 'wardenRise');

  return game;
}

export const heal = (game) => heroesOf(game).forEach((hero) => (hero.hp = hero.maxHp));

// he turns to the hero where he is put, and the move begins; the health the hero lost comes back
export function playMove(game, move, { ticks, offset = 100, steer = () => {} }) {
  const { player, boss } = game;
  stand(game, player, court.left + offset);
  Object.assign(player, { hitstun: 0, invincible: 0, facing: boss.x > player.x ? 1 : -1 });
  heal(game);
  startMove(game, boss, move);
  for (let i = 0; i < ticks; i++) {
    steer(i, boss.duel);
    runTicks(game, 1);
  }

  ['left', 'right', 'jump'].forEach((action) => release(game, action));

  return player.maxHp - player.hp;
}
