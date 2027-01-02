import { startCoop } from '../../src/sim/coop/partner.js';
import { heroesOf } from '../../src/sim/coop/heroes.js';
import { startMove } from '../../src/sim/fighters/actions.js';
import { selectMission, startPlay } from '../../src/sim/stage/flow.js';
import { stand } from './ride-game.js';
import { createTestGame, release, runTicks } from './test-game.js';

const SCREEN = 384;
const LONGEST_WAIT = 2000;

// a boss who never comes fails the test instead of holding it for good
function runUntil(game, isSo) {
  for (let i = 0; i < LONGEST_WAIT; i++) {
    runTicks(game, 1);
    if (isSo()) {
      return;
    }
  }

  throw new Error('the boss never came to it');
}

export const heal = (game) => heroesOf(game).forEach((hero) => (hero.hp = hero.maxHp));

// the last place of a mission and the boss who fights there in moves of his own, from `rises` on
export function bossDuel({ mission, kind, rises }) {
  const zoneIndex = mission.zones.length - 1;
  const zone = mission.zones[zoneIndex];
  const arena = zone.right - SCREEN;
  const keepHimAlone = (game) => {
    game.fighters = game.fighters.filter((one) => one.side === 'player' || one.kind === kind);
  };

  function meet({ partner = null } = {}) {
    const game = createTestGame();
    if (partner) {
      startCoop(game, partner);
    }

    selectMission(game, mission.index);
    startPlay(game);
    Object.assign(game.stage, { zoneIndex, waveIndex: zone.waves.length - 2, spawnQueue: [] });
    game.arena = { left: arena, right: zone.right };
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

  function duel(options = {}) {
    const game = meet(options);
    runUntil(game, () => game.boss.duel && game.boss.move?.id !== rises);

    return game;
  }

  // he turns to the hero where he is put, and the move begins; the health the hero lost comes back. `from` is where
  // he himself stands
  function playMove(game, move, { ticks, offset = 260, from = null, steer = () => {} }) {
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

  return { zone, arena, meet, duel, playMove };
}
