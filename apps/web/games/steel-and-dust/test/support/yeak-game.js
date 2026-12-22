import { ENEMY_MOVES } from '../../src/data/enemies/enemy-moves.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { startMove } from '../../src/sim/fighters/actions.js';
import { spawnEnemy } from '../../src/sim/stage/spawn-enemy.js';
import { buildTerrain, useTerrain } from './terrain-game.js';
import { createPlayingGame, runTicks } from './test-game.js';

export const ROAD = 184;
export const COURT = MISSIONS.findIndex((mission) => mission.theme === 'phnomDa');

// the Yeak up out of the water beside a level road, or one with `ground` of its own, facing the hero
export function yeakGame({ at = 260, hero = 120, ground = [] } = {}) {
  const heard = [];
  const game = createPlayingGame({ io: { sfx: (key) => heard.push(key) } });
  useTerrain(game, buildTerrain({ ground }));
  game.arena = { left: 0, right: 384 };
  game.player.x = hero;
  game.crates = [];

  spawnEnemy(game, 'yeak', 1);
  const { boss } = game;
  Object.assign(boss, { surfacing: 0, entering: false, x: at, facing: hero < at ? -1 : 1 });
  boss.ai.cooldown = 9999;
  boss.ai.kit = { readyAt: {}, ultReadyAt: 0, chain: null, greeted: true };

  return { game, boss, heard };
}

export function playMove(game, boss, id, ticks) {
  startMove(game, boss, id);
  runTicks(game, ticks);

  return ENEMY_MOVES[id];
}
