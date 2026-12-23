import { describe, expect, it } from 'vitest';
import { takeOwnWay } from '../../../../src/sim/brains/enemy/own-ways.js';
import { spawnRaiderAt } from '../../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../../support/test-game.js';

function bearer({ distance = 60, ...fields } = {}) {
  const game = createPlayingGame();
  const { x, y } = game.player;
  const raider = spawnRaiderAt(game, 'thornman', { x: x + distance, y });
  Object.assign(raider, fields);

  return { game, raider };
}

// as think-enemy.js does before it: he is faced to the hero, wherever the hero is
function think(game, raider) {
  const gap = game.player.x - raider.x;
  raider.facing = gap >= 0 ? 1 : -1;

  return takeOwnWay(game, raider, { distance: Math.abs(gap), playerDown: false });
}

describe('a Thorn Bearer', () => {
  it('walks on at the hero before the others, though it is not his turn to strike', () => {
    const { game, raider } = bearer();

    expect(think(game, raider)).toBe(true);
    expect(raider.state).toBe('walk');
    expect(raider.vx).toBeLessThan(0);
  });

  it('plants his hurdle in front of him and waits', () => {
    const { game, raider } = bearer({ distance: 30 });

    expect(think(game, raider)).toBe(true);
    expect(raider.state).toBe('idle');
  });

  it('fights as any raider once it is his turn', () => {
    const { game, raider } = bearer({ hasToken: true });

    expect(think(game, raider)).toBe(false);
  });

  it('comes round slowly to a hero who has got behind him, his back to him till then', () => {
    const { game, raider } = bearer({ hasToken: true });
    think(game, raider);
    game.player.x = raider.x + 40;
    let ticks = 0;
    while (think(game, raider)) {
      ticks++;
      expect(raider.facing).toBe(-1);
      expect(raider.vx).toBe(0);
    }

    expect(raider.facing).toBe(1);
    expect(ticks).toBe(raider.def.slowTurn - 1);
  });

  it('begins again when the hero is back before him', () => {
    const { game, raider } = bearer({ hasToken: true });
    think(game, raider);
    const { x } = game.player;
    game.player.x = raider.x + 40;
    think(game, raider);
    game.player.x = x;
    think(game, raider);

    expect(raider.ai.turned).toBe(0);
    expect(raider.facing).toBe(-1);
  });
});
