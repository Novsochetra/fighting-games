import { createFallingBlocks, updateFallingBlocks } from '../../src/sim/hazards/falling-blocks.js';
import { createTerrainGame } from './terrain-game.js';

// a level road with a block hung over x 300, the hero still short of its trigger
export function blockGame(stays) {
  const game = createTerrainGame({ ground: [[0, 0]] });
  game.terrain = { ...game.terrain, platforms: [...game.terrain.platforms] };
  game.fallingBlocks = createFallingBlocks([
    { x: 300, trigger: 200, stays, ceiling: 40, floor: 184 },
  ]);
  game.player.x = 100;

  return game;
}

export function runBlocks(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateFallingBlocks(game);
  }
}
