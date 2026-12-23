import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { FENCE } from '../../../src/data/lake-hazards.js';
import { THORN_PRICK } from '../../../src/data/thorn-fences.js';
import { updateFences } from '../../../src/sim/hazards/fences.js';
import { updateThornPricks } from '../../../src/sim/hazards/thorn-pricks.js';
import { createLootGame, spawnEnemy } from '../../support/loot-game.js';
import { createFences } from '../../../src/sim/hazards/fences.js';
import { FENCE_AT, heapGame, heapRoad } from '../../support/heap-road.js';

const HIT = { state: 'hurt', stateTime: 20 };
let road;

beforeAll(() => {
  road = heapRoad();
});

afterAll(() => road.leave());

function fenced(kind = 'knife') {
  const at = road.at(FENCE_AT);
  const { game, sounds, raiders } = heapGame({ x: at - 60, raiders: [[kind, at - 12]] });
  updateFences(game);
  sounds.length = 0;

  return { game, sounds, raider: raiders[0], fence: game.fences[0] };
}

describe('a thorn fence', () => {
  it('pricks a raider knocked back into it, as a hit of the hero’s', () => {
    const { game, sounds, raider, fence } = fenced();
    const { score } = game;
    Object.assign(raider, { ...HIT, vx: 4, x: fence.x - 9 });
    updateThornPricks(game);

    expect(raider.hp).toBe(raider.maxHp - THORN_PRICK.damage);
    expect(raider.vx).toBeLessThan(0);
    expect(game.score).toBeGreaterThan(score);
    expect(game.combo.count).toBe(1);
    expect(sounds).toContain('thornPrick');
    expect(game.particles.some(({ kind }) => kind === 'lump')).toBe(true);
    expect(fence.shake).toBe(FENCE.shake);
    expect(fence.hits).toBe(0);
  });

  it('pricks the hero too', () => {
    const { game, fence } = fenced();
    const { player } = game;
    Object.assign(player, { state: 'juggle', airborne: true, vx: 3, x: fence.x - 8 });
    updateThornPricks(game);

    expect(player.hp).toBeLessThan(player.maxHp);
  });

  it('pricks once a throw, and again the next time', () => {
    const { game, raider, fence } = fenced();
    Object.assign(raider, { ...HIT, vx: 4, x: fence.x - 9 });
    updateThornPricks(game);
    Object.assign(raider, { vx: 4 });
    updateThornPricks(game);
    expect(raider.hp).toBe(raider.maxHp - THORN_PRICK.damage);

    raider.state = 'idle';
    updateThornPricks(game);
    Object.assign(raider, { ...HIT, vx: 4 });
    updateThornPricks(game);
    expect(raider.hp).toBe(raider.maxHp - 2 * THORN_PRICK.damage);
  });

  it('leaves alone who walks up to it, is thrown away from it or over it, or finds it broken', () => {
    const cases = [
      { state: 'walk', vx: 1 },
      { ...HIT, vx: -4 },
      { ...HIT, vx: 4, lift: 60 },
      { ...HIT, vx: 4, broken: true },
    ];
    for (const { lift = 0, broken, ...fields } of cases) {
      const { game, raider, fence } = fenced();
      Object.assign(raider, { ...fields, x: fence.x - 9, y: raider.y - lift });
      fence.hits = broken ? FENCE.hits : 0;
      updateThornPricks(game);

      expect(raider.hp).toBe(raider.maxHp);
    }
  });
});

it('is not what any other road’s stakes are', () => {
  road.leave();
  const { game } = createLootGame();
  game.fences = createFences([{ x: 300, y: game.player.y }]);
  const raider = spawnEnemy(game, 'knife', 291);
  Object.assign(raider, { ...HIT, vx: 4 });
  updateThornPricks(game);
  expect(raider.hp).toBe(raider.maxHp);

  game.fences[0].hurdle = true;
  updateThornPricks(game);
  expect(raider.hp).toBeLessThan(raider.maxHp);
  road = heapRoad();
});
