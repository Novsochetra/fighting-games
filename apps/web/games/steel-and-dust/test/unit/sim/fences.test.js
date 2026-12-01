import { describe, expect, it } from 'vitest';
import { FENCE } from '../../../src/data/lake-hazards.js';
import {
  createFences,
  isBroken,
  strikeFence,
  updateFences,
} from '../../../src/sim/hazards/fences.js';
import { createLootGame, soundKeys, spawnEnemy } from '../../support/loot-game.js';

const AT = 300;

function fencedGame() {
  const { game, sounds } = createLootGame();
  game.fences = createFences([{ x: AT, y: game.player.y }]);
  game.player.x = AT - 40;

  return { game, sounds, fence: game.fences[0] };
}

function strikeAndWait(game, fence) {
  strikeFence(game, fence);
  for (let i = 0; i < FENCE.cooldown; i++) {
    updateFences(game);
  }
}

describe('the stake fence', () => {
  it('holds the hero back on its side, on foot or in the air', () => {
    const { game } = fencedGame();
    updateFences(game);

    Object.assign(game.player, { x: AT + 20, airborne: true, y: game.player.y - 60 });
    updateFences(game);

    expect(game.player.x).toBe(AT - FENCE.halfWidth);
  });

  it('holds a raider back on the far side too', () => {
    const { game } = fencedGame();
    const raider = spawnEnemy(game, 'grunt', AT + 30);
    updateFences(game);

    raider.x = AT - 30;
    updateFences(game);

    expect(raider.x).toBe(AT + FENCE.halfWidth);
  });

  it('breaks at the third blow, half broken before it, and lets everyone by', () => {
    const { game, sounds, fence } = fencedGame();
    updateFences(game);

    strikeAndWait(game, fence);
    strikeAndWait(game, fence);
    expect(isBroken(fence)).toBe(false);
    strikeAndWait(game, fence);

    expect(isBroken(fence)).toBe(true);
    expect(soundKeys(sounds)).toEqual(['blunt', 'blunt', 'break']);
    game.player.x = AT + 30;
    updateFences(game);
    expect(game.player.x).toBe(AT + 30);
  });

  it('counts blows a cooldown apart, so one long swing is one blow', () => {
    const { game, fence } = fencedGame();

    strikeFence(game, fence);
    strikeFence(game, fence);

    expect(fence.hits).toBe(1);
  });
});
