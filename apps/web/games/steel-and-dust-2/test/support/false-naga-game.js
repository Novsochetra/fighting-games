import { ENEMY_MOVES } from '../../src/data/enemies/enemy-moves.js';
import { MISSIONS } from '../../src/data/missions/index.js';
import { startMove } from '../../src/sim/fighters/actions.js';
import { resetRun } from '../../src/sim/reset-run.js';
import { groundAt } from '../../src/sim/stage/terrain.js';
import { createCoopGame } from './coop-game.js';
import { createPlayingGame, runTicks } from './test-game.js';

export const ISLAND_ROAD = MISSIONS.findIndex((mission) => mission.theme === 'neakPean');
const mission = MISSIONS[ISLAND_ROAD];
export const ISLAND = mission.zones.at(-1);
export const across = (offset) => ISLAND.left + offset;
export const PLACE = { left: across(58), middle: across(137), right: across(218) };
// the False Naga breaks and sinks before the loot time runs
export const BREAKS_TICKS = 600;

const IT_COMES = 60;
const STEPS_UP = 130;

function putHero(game, hero, offset) {
  const x = across(offset);
  Object.assign(hero, { x, y: groundAt(game.terrain, x) });
}

// the heroes come up onto the island's paving, where the False Naga is about to rise
export function atTheIsland({ hero = 130, two = false } = {}) {
  const heard = [];
  const io = { sfx: (key) => heard.push(key) };
  const game = two ? createCoopGame({ io }) : createPlayingGame({ io });
  resetRun(game, ISLAND_ROAD);
  game.mode = 'play';
  game.stage.zoneIndex = mission.zones.length - 1;
  game.camera.x = ISLAND.left;
  game.crates = [];
  putHero(game, game.player, STEPS_UP);
  for (let i = 0; i < IT_COMES && !game.boss; i++) {
    runTicks(game, 1);
  }

  putHero(game, game.player, hero);
  if (two) {
    putHero(game, game.partner, hero + 20);
  }

  return { game, boss: game.boss, heard };
}

// risen and standing at a chosen place, its own AI held off so that a test picks its moves
export function itIsUp({ at = 'middle', hero = 130 } = {}) {
  const island = atTheIsland({ hero });
  const { game, boss } = island;
  while (boss.surfacing > 0) {
    runTicks(game, 1);
  }

  const x = PLACE[at];
  const facing = game.player.x >= x ? 1 : -1;
  boss.ai.cooldown = 9999;
  const y = 136 + (at === 'right' ? 10 : 0);
  Object.assign(boss, { x, facing, y });
  Object.assign(boss.pool, { stood: -9999, seat: { x, y }, lean: null });

  return island;
}

export function playMove(game, boss, id, ticks) {
  startMove(game, boss, id);
  runTicks(game, ticks);

  return ENEMY_MOVES[id];
}

export const shotsOf = (game, kind) => game.projectiles.filter((shot) => shot.kind === kind);
