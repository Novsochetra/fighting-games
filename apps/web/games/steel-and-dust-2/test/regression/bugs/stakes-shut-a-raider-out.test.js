import { afterEach, beforeEach, expect, it } from 'vitest';
import { FENCE } from '../../../src/data/lake-hazards.js';
import { createFences } from '../../../src/sim/hazards/fences.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { FENCE_AT, heapGame, heapRoad, play } from '../../support/heap-road.js';
import { seededRandom } from '../../support/seeded-random.js';

// Bug: a raider still coming in is free of the screen's edges, so the stakes his own side left just
// inside one held him behind it for good. He walked on the spot out of sight, counted as standing, and
// the zone never ended.
const originalRandom = Math.random;
const CAMERA = 270;
const LEFT = { hits: FENCE.hits - 2, ownFloor: true };
let road;

beforeEach(() => {
  Math.random = seededRandom(24);
  road = heapRoad();
});

afterEach(() => {
  Math.random = originalRandom;
  road.leave();
});

it('a raider walks in past stakes that stand across his way at the edge of the screen', () => {
  const { game } = heapGame({ x: road.at(CAMERA + 160) });
  const hero = game.player;
  game.fences = [];
  spawnEnemy(game, 'knife', -1);
  const knife = game.fighters.at(-1);
  const [fence] = createFences([{ x: game.camera.x + 1, y: hero.y }]);
  game.fences = [{ ...fence, ...LEFT }];
  expect(knife).toMatchObject({ entering: true });
  expect(knife.x).toBeLessThan(fence.x);

  play(game, 200, () => {
    hero.x = Math.min(hero.x + 1, road.at(CAMERA + 260));
  });

  expect(knife.entering).toBe(false);
  expect(knife.x).toBeGreaterThan(fence.x);
  expect(knife.x).toBeGreaterThan(game.camera.x);
});

it('with thorns on both sides of the hero he comes in by his own side’s stakes, not behind the road’s own fence', () => {
  const { game } = heapGame({ x: road.at(FENCE_AT - 60) });
  game.camera.x = road.at(FENCE_AT - 320);
  const [fence] = createFences([{ x: road.at(FENCE_AT - 260), y: game.player.y }]);
  game.fences.push({ ...fence, ...LEFT });
  spawnEnemy(game, 'knife', 1);
  const knife = game.fighters.at(-1);
  expect(knife.x).toBeLessThan(fence.x);

  play(game, 60, () => {
    game.camera.x = road.at(FENCE_AT - 320);
  });
  expect(knife.entering).toBe(false);
});
