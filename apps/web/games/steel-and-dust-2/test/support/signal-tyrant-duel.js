import { MISSIONS } from '../../src/data/missions/index.js';
import { startCoop } from '../../src/sim/coop/partner.js';
import { heroesOf } from '../../src/sim/coop/heroes.js';
import { startMove } from '../../src/sim/fighters/actions.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { stand } from './ride-game.js';
import { createTestGame, release, runTicks } from './test-game.js';

export const banteaySrei = MISSIONS.find((one) => one.theme === 'banteaySreiDawn');
export const platform = banteaySrei.zones[banteaySrei.zones.length - 1];
// the left edge of the screen he is fought on
export const arena = platform.right - 384;

const LONGEST_WAIT = 2000;

// a boss who never comes fails the test instead of holding it for good
function runUntil(game, isSo) {
  for (let i = 0; i < LONGEST_WAIT; i++) {
    runTicks(game, 1);
    if (isSo()) {
      return;
    }
  }

  throw new Error('the Signal Tyrant never came to it');
}

function keepHimAlone(game) {
  game.fighters = game.fighters.filter(({ side, kind }) => side === 'player' || kind === 'tyrant');
}

export function meetSignalTyrant({ partner = null } = {}) {
  const game = createTestGame();
  if (partner) {
    startCoop(game, partner);
  }

  selectMission(game, banteaySrei.index);
  startPlay(game);
  const zoneIndex = banteaySrei.zones.length - 1;
  const waveIndex = platform.waves.length - 2;
  Object.assign(game.stage, { zoneIndex, waveIndex, spawnQueue: [] });
  game.arena = { left: arena, right: platform.right };
  game.camera.x = arena;
  for (const hero of game.fighters) {
    stand(game, hero, arena + 230);
  }

  runUntil(game, () => {
    keepHimAlone(game);

    return game.boss;
  });

  return game;
}

export function duelWithSignalTyrant(options = {}) {
  const game = meetSignalTyrant(options);
  runUntil(game, () => game.boss.duel && game.boss.move?.id !== 'tyrantRise');

  return game;
}

export const heal = (game) => heroesOf(game).forEach((hero) => (hero.hp = hero.maxHp));

// he turns to the hero where he is put, and the move begins; the health the hero lost comes back. `from` is where
// he himself stands
export function playMove(game, move, { ticks, offset = 260, from = null, steer = () => {} }) {
  const { player, boss } = game;
  stand(game, player, arena + offset);
  boss.x = from === null ? boss.x : arena + from;
  Object.assign(player, { hitstun: 0, invincible: 0, facing: boss.x > player.x ? 1 : -1 });
  game.projectiles = [];
  heal(game);
  startMove(game, boss, move);
  for (let i = 0; i < ticks; i++) {
    steer(i, boss.duel);
    runTicks(game, 1);
  }

  ['left', 'right', 'jump'].forEach((action) => release(game, action));

  return player.maxHp - player.hp;
}
