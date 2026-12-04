import { describe, expect, it } from 'vitest';
import { createCrumbles, updateCrumbles } from '../../../src/sim/hazards/crumbles.js';
import { createTerrainGame } from '../../support/terrain-game.js';

function crumbleGame() {
  const game = createTerrainGame({ ground: [[0, 0]] });
  const deck = { x: 240, y: 184, width: 96, kind: 'tile', depth: 16 };
  game.terrain = { ...game.terrain, platforms: [deck] };
  game.fallingBlocks = [];
  game.crumbles = createCrumbles([
    {
      zone: 0,
      platform: { x: 240, y: 184, width: 96 },
      block: { from: 240, to: 272, top: 152 },
      below: 0.5,
      warn: 30,
    },
  ]);
  game.stage.zoneIndex = 0;
  game.boss = { hp: 100, maxHp: 100 };

  return game;
}

const run = (game, ticks) => {
  for (let i = 0; i < ticks; i++) {
    updateCrumbles(game);
  }
};

describe('a ledge that gives way in the boss fight', () => {
  it('holds while the boss is strong, warns once it is worn down, then falls away', () => {
    const game = crumbleGame();

    run(game, 20);
    expect(game.crumbles[0].state).toBe('whole');

    game.boss.hp = 50;
    run(game, 10);
    expect(game.crumbles[0].state).toBe('warning');
    expect(game.terrain.platforms).toHaveLength(1);

    const before = game.terrain;
    run(game, 30);
    expect(game.crumbles[0].state).toBe('gone');
    expect(game.terrain).not.toBe(before);
    expect(game.terrain.platforms).toHaveLength(0);
    expect(game.terrain.gone).toEqual([{ from: 240, to: 272, top: 152 }]);
    expect(game.fallingBlocks.length).toBe(6);
  });
});
