import { afterEach, describe, expect, it } from 'vitest';
import { GONG } from '../../../src/data/gong-bearer.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { GONG_BEARER } from '../../../src/data/enemies/types/gong-bearer.js';
import { thinkGongBearer } from '../../../src/sim/brains/enemy/gong-bearer.js';
import { walk } from '../../../src/sim/brains/enemy/movement.js';
import { blocksHit } from '../../../src/sim/combat/guard.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { createPlayingGame } from '../../support/test-game.js';

const originalRandom = Math.random;
const LIGHT = { damage: 7 };
const def = GONG_BEARER.gongman;

// a Gong Bearer facing left, and a hero in front of him
const bearer = (fields = {}) => ({ x: 100, y: 200, facing: -1, state: 'idle', def, ...fields });
const hero = (fields = {}) => ({ x: 80, y: 200, airborne: false, ...fields });
const during = (id, moveTime) => bearer({ state: 'attack', move: ENEMY_MOVES[id], moveTime });

// what he starts with a hero `distance` away, his wait to beat already over
function thinking(distance, { roll = 0, ready = true, others = [] } = {}) {
  const game = createPlayingGame();
  const x = game.camera.x + 120;
  game.player.x = x;
  const raider = spawnRaiderAt(game, 'gongman', { x: x + distance, y: game.player.y });
  Object.assign(raider, { hasToken: true, facing: -1 });
  Object.assign(raider.ai, { cooldown: 0, beatAt: ready ? 0 : game.tickCount + 1 });
  game.fighters.push(...others);
  Math.random = () => roll;
  thinkGongBearer(game, raider, { distance, playerDown: false });

  return raider.move?.id ?? null;
}

afterEach(() => {
  Math.random = originalRandom;
});

describe('the gong', () => {
  it('turns a light blow from the front while he stands, walks or shoves', () => {
    expect(blocksHit(hero(), bearer(), LIGHT)).toBe(true);
    expect(blocksHit(hero(), bearer({ state: 'walk' }), LIGHT)).toBe(true);
    expect(blocksHit(hero(), during('gongShove', 40), LIGHT)).toBe(true);
  });

  it('lets past a blow from behind, from over its top or through its weight', () => {
    expect(blocksHit(hero({ x: 120 }), bearer(), LIGHT)).toBe(false);
    expect(blocksHit(hero({ airborne: true, y: 180 }), bearer(), LIGHT)).toBe(false);
    expect(blocksHit(hero(), bearer(), { damage: 14 })).toBe(false);
  });

  it('is aside for the whole of a swing and of a beating', () => {
    expect(blocksHit(hero(), during('gongSwing', 1), LIGHT)).toBe(false);
    expect(blocksHit(hero(), during('gongBeat', 1), LIGHT)).toBe(false);
    expect(blocksHit(hero(), during('gongBeat', 120), LIGHT)).toBe(false);
  });
});

describe('what the Gong Bearer does', () => {
  it('beats his gong from 60 to 200 away once his wait is over', () => {
    expect(thinking(GONG.beatFrom)).toBe('gongBeat');
    expect(thinking(GONG.beatTo)).toBe('gongBeat');
    expect(thinking(GONG.beatFrom - 2)).not.toBe('gongBeat');
    expect(thinking(GONG.beatTo + 2)).toBe(null);
    expect(thinking(120, { ready: false })).toBe(null);
  });

  it('waits while another beats', () => {
    const other = { move: ENEMY_MOVES.gongBeat, def, side: 'enemy', state: 'attack', x: 0, y: 0 };

    expect(thinking(120, { others: [other] })).toBe(null);
  });

  it('shoves a hero up close and swings at one a step off', () => {
    expect(thinking(16)).toBe('gongShove');
    expect(thinking(16, { roll: 0.9 })).toBe('gongSwing');
    expect(thinking(26, { roll: 0.9 })).toBe('gongSwing');
  });

  it('is slow to turn, so a hero can get behind him', () => {
    expect(def.turns.ticks).toBeGreaterThanOrEqual(16);
  });
});

describe('a raider called on by the third stroke', () => {
  it('walks half again as fast until the call wears off', () => {
    const raider = { facing: 1, animTime: 10, def: { speed: 1 }, hurriedUntil: 20 };
    walk(raider, 1, 1);
    expect(raider.vx).toBe(GONG.hurry);

    raider.animTime = 20;
    walk(raider, 1, 1);
    expect(raider.vx).toBe(1);
  });
});
