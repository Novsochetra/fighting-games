import { beforeEach, describe, expect, it } from 'vitest';
import { createGallopGame } from '../../../support/gallop-game.js';
import { runTicks } from '../../../support/test-game.js';

let game;
let raft;
let roof;

beforeEach(() => {
  game = createGallopGame();
  [raft] = game.boats;
  [roof] = raft.roofs;
  raft.x += 500;
  roof.x += 500;
  Object.assign(game.player, { x: roof.x + roof.width / 2, y: roof.y, airborne: false });
  game.stage.zoneIndex = game.gallop.index;
  game.camera.x = raft.x - 76;
});

function walk(way, ticks) {
  const { player } = game;
  game.input.held[way] = true;
  for (let i = 0; i < ticks && player.y !== raft.y; i++) {
    runTicks(game, 1);
  }

  game.input.held[way] = false;
}

describe('the ends of the thatch', () => {
  it.each(['left', 'right'])('let a hero who holds %s walk off, down onto the deck', (way) => {
    const { player } = game;
    const health = player.hp;
    walk(way, 120);

    expect(player.y).toBe(raft.y);
    expect(player.airborne).toBe(false);
    expect(player.x).toBeGreaterThan(raft.x);
    expect(player.x).toBeLessThan(raft.x + raft.width);
    expect(player.hp).toBe(health);
  });

  it('are no way into the lake: the end of the deck still stops his feet', () => {
    const { player } = game;
    Object.assign(player, { x: raft.x + 20, y: raft.y });
    game.input.held.left = true;
    runTicks(game, 90);

    expect(player.y).toBe(raft.y);
    expect(player.x).toBeGreaterThanOrEqual(raft.x);
  });
});
