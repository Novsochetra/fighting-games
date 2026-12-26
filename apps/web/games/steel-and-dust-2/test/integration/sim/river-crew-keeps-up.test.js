import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { placeOnGround } from '../../../src/sim/fighters/terrain-motion.js';
import { spawnEnemy } from '../../../src/sim/stage/spawn-enemy.js';
import { indexOf, mission, raidersOf, standing, step } from '../../support/river-crew.js';
import { routeGame, startAt } from '../../support/route-walker.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const VIEW = 384;
const RUNS = 2.4;
const originalRandom = Math.random;

beforeEach(() => {
  Math.random = seededRandom(2614);
});

afterEach(() => {
  Math.random = originalRandom;
});

const isSeen = ({ camera }, { x, surfacing }) =>
  !(surfacing > 0) && x > camera.x && x < camera.x + VIEW;

function runsOn(scene, waveIndex) {
  const { game } = routeGame('neakPean', indexOf(scene));
  const zone = mission.zones[indexOf(scene)];
  startAt(game, zone.waves[waveIndex].at - 40);
  Object.assign(game.stage, { waveIndex: waveIndex - 1, spawnQueue: [], waveDelay: 0 });
  Object.assign(game, { arena: { left: zone.left, right: zone.right } });
  game.camera.x = game.player.x - VIEW / 2;

  const seen = { empty: 0, furthest: 0 };
  let empty = 0;
  for (let i = 0; i < 900; i++) {
    const { player, camera } = game;
    player.x = Math.min(zone.right - 90, player.x + RUNS);
    placeOnGround(game.terrain, player);
    Object.assign(player, { hp: player.maxHp, invincible: 9 });
    runTicks(game, 1);
    const raiders = raidersOf(game).filter(({ state }) => state !== 'ko');
    const isCalled = game.stage.waveIndex === waveIndex;
    empty = !isCalled || raiders.some((raider) => isSeen(game, raider)) ? 0 : empty + 1;
    seen.empty = Math.max(seen.empty, empty);
    const away = raiders.map(({ x }) => Math.max(camera.x - x, x - camera.x - VIEW));
    seen.furthest = Math.max(seen.furthest, ...away);
  }

  return seen;
}

describe('the river crew after a hero who runs on', () => {
  it.each([
    ['edge', 2],
    ['causeway', 2],
    ['pools', 1],
    ['conduit', 0],
    ['conduit', 2],
    ['conduit', 3],
  ])('meet him in the picture he is in: %s, wave %i', (scene, wave) => {
    const { empty, furthest } = runsOn(scene, wave);

    expect(furthest).toBeLessThan(60);
    expect(empty).toBeLessThan(120);
  });

  it.each([
    ['ahead of him', 'pools', 292, 1],
    ['behind him, where a wall closes the way ahead', 'conduit', 940, -1],
  ])('come in %s', (_, scene, hero, side) => {
    const { game, zone } = standing(scene, hero);
    game.arena = { left: zone.left, right: zone.right };
    spawnEnemy(game, 'poler', -1);
    const [raider] = raidersOf(game);
    raider.x = game.camera.x - 90;
    step(game, 1);

    const edge = side > 0 ? game.camera.x + VIEW : game.camera.x;
    expect((raider.x - edge) * side).toBeGreaterThan(0);
    expect((raider.x - edge) * side).toBeLessThan(20);
  });
});
