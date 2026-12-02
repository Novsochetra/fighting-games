import { describe, expect, it } from 'vitest';
import {
  carryPiece,
  escapeWithLoot,
  isAtTheEdge,
  pieceToSteal,
  snatchLoot,
} from '../../../src/sim/items/loot-carry.js';
import { createLootGame, piece, soundKeys, spawnEnemy } from '../../support/loot-game.js';

// the screen shows 0 to 384 of a road with no zone locked
function thiefGame(x = 200) {
  const { game, sounds } = createLootGame();
  game.camera.x = 0;
  game.arena = null;
  const thief = spawnEnemy(game, 'macaque', x);

  return { game, sounds, thief };
}

describe('the Thief Monkey and the loot it steals', () => {
  it('goes for the nearest piece lying on the road, in sight and in reach', () => {
    const { game, thief } = thiefGame();
    const near = piece({ x: 230, landed: true });
    game.loot = [
      piece({ x: 180, rolling: false }),
      piece({ x: 190, landed: true, taken: true }),
      piece({ x: 210, landed: true, carrier: {} }),
      piece({ x: 450, landed: true }),
      near,
      piece({ x: 260, landed: true }),
    ];
    expect(pieceToSteal(game, thief)).toBe(near);
    expect(pieceToSteal(game, thief, 20)).toBeNull();
  });

  it('snatches only a piece right at its hands', () => {
    const { game, sounds, thief } = thiefGame();
    const coin = piece({ x: 230, landed: true });
    game.loot = [coin];
    snatchLoot(game, thief);
    expect(coin.carrier).toBeUndefined();
    coin.x = 204;
    snatchLoot(game, thief);
    expect(coin.carrier).toBe(thief);
    expect(thief.ai.loot).toBe(coin);
    expect(soundKeys(sounds)).toEqual(['clink']);
  });

  it('carries the piece on its back, and drops it bouncing when a blow lands', () => {
    const { thief } = thiefGame();
    const coin = piece({ landed: true, carrier: thief });
    thief.ai.loot = coin;
    carryPiece(coin);
    expect({ x: coin.x, y: coin.y }).toEqual({ x: thief.x, y: thief.y - 11 });
    thief.state = 'hurt';
    carryPiece(coin);
    expect(coin.carrier).toBeNull();
    expect(thief.ai.loot).toBeNull();
    expect(coin.vy).toBeLessThan(0);
    expect(coin.landed).toBe(false);
  });

  it('gets away with it at either edge of the screen', () => {
    const { game, sounds, thief } = thiefGame(380);
    expect(isAtTheEdge(game, thief)).toBe(true);
    thief.x = 200;
    expect(isAtTheEdge(game, thief)).toBe(false);
    thief.x = 4;
    expect(isAtTheEdge(game, thief)).toBe(true);
    const coin = piece({ carrier: thief });
    game.loot = [coin, piece({ x: 50 })];
    thief.ai.loot = coin;
    escapeWithLoot(game, thief);
    expect(game.loot).not.toContain(coin);
    expect(game.loot).toHaveLength(1);
    expect(thief.removed).toBe(true);
    expect(game.floaters.map((floater) => floater.text)).toEqual(['Stolen!']);
    expect(soundKeys(sounds)).toEqual(['warp']);
  });
});
