import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { createFences, updateFences } from '../../../src/sim/hazards/fences.js';
import { FENCE_AT, heapGame, heapRoad, play } from '../../support/heap-road.js';

let road;

beforeEach(() => {
  road = heapRoad();
});

afterEach(() => road.leave());

// a hurdle still stands before him as the last fight is won, and the zone's last screen locks past it
function pinned() {
  const x = road.at(FENCE_AT + 80);
  const { game } = heapGame({ x: x - 10 });
  const { player } = game;
  game.fences = createFences([{ x, y: player.y }]).map((fence) => ({ ...fence, hurdle: true }));
  updateFences(game);
  Object.assign(game, { arena: { left: x + 14, right: x + 398 } });
  game.camera.x = game.arena.left;

  return { game, player };
}

describe('a hurdle the screen has locked past', () => {
  it('no longer holds a hero brought over it, who would be pinned at the edge', () => {
    const { game, player } = pinned();
    const { left } = game.arena;
    game.input.held.right = true;
    play(game, 30);

    expect(player.x).toBeGreaterThan(left + 20);
  });
});
