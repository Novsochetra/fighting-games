import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { DROP } from '../../../src/data/ambush.js';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { HANGER } from '../../../src/data/roof-hanger.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { startAmbush } from '../../../src/sim/stage/ambush.js';
import { spawnRaiderAt } from '../../../src/sim/stage/spawn-enemy.js';
import { seededRandom } from '../../support/seeded-random.js';
import { buildTerrain, useTerrain } from '../../support/terrain-game.js';
import { createPlayingGame, runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;
const ROOF = { from: 0, to: 600, bottom: 40 };

function cave() {
  const sounds = [];
  const terrain = { ...buildTerrain({ ground: [[0, 0]] }), ceilings: [ROOF] };
  const game = useTerrain(createPlayingGame({ io: { sfx: (key) => sounds.push(key) } }), terrain);

  game.missionIndex = MISSIONS.findIndex((mission) => mission.theme === 'phnomBanan');
  game.arena = { left: 0, right: 384 };
  Object.assign(game.player, { x: 200, invincible: 0 });

  return { game, sounds };
}

function hangerAt(game, x) {
  return spawnRaiderAt(game, 'hanger', { x, y: game.player.y });
}

function struckBy(moveId, distance) {
  const { game } = cave();
  const hanger = hangerAt(game, 200 + distance);
  hanger.facing = -1;
  startMove(game, hanger, moveId);
  const { hp, x } = game.player;
  // a blow that lands holds both of them still for a few ticks
  runTicks(game, moveLength(ENEMY_MOVES[moveId]) + ENEMY_MOVES[moveId].hitstop);

  return { cost: hp - game.player.hp, dragged: game.player.x - x, game, hanger };
}

beforeEach(() => {
  Math.random = seededRandom(5);
});
afterEach(() => {
  Math.random = originalRandom;
});

describe("the Roof Hanger's blows", () => {
  it('strike with one hook and then with both', () => {
    const { cost, game, hanger } = struckBy('hangerHook', 24);

    expect(cost).toBe(ENEMY_MOVES.hangerHook.damage);
    expect(hanger.move.id).toBe('hangerCross');

    const before = game.player.hp;
    Object.assign(game.player, { x: hanger.x - 20, invincible: 0, state: 'idle' });
    runTicks(game, moveLength(ENEMY_MOVES.hangerCross));

    expect(before - game.player.hp).toBe(ENEMY_MOVES.hangerCross.damage);
  });

  it('drag the hero a block toward him with the hook on the rope', () => {
    const { cost, dragged } = struckBy('hangerPull', 52);

    expect(cost).toBe(ENEMY_MOVES.hangerPull.damage);
    expect(dragged).toBeGreaterThan(11);
    expect(dragged).toBeLessThan(21);
  });
});

describe('a Roof Hanger on his rope', () => {
  it('is out of reach under two seconds, then lands striking somewhere else', () => {
    const { game } = cave();
    const hanger = hangerAt(game, 260);
    game.player.invincible = 9999;
    startMove(game, hanger, 'hangerRopeAway');
    hanger.ropeTop = ROOF.bottom;
    const from = hanger.x;
    let gone = 0;
    const slammed = () => hanger.move?.id === 'hangerSlam';

    for (let tick = 0; tick < 200 && !slammed(); tick++) {
      runTicks(game, 1);
      gone += hurtBox(hanger) ? 0 : 1;
    }

    expect(slammed()).toBe(true);
    expect(gone).toBeLessThanOrEqual(120);
    expect(Math.abs(hanger.x - from)).toBeGreaterThanOrEqual(HANGER.apart);
    expect(hanger.y).toBe(game.player.y);
  });

  it('waits under the roof when a wave drops him, and lets go with dust and a bat', () => {
    const { game, sounds } = cave();
    startAmbush(game, { kind: 'hanger', ambush: 'drop', slot: 0 });
    const mark = game.projectiles.find((shot) => shot.kind === 'dropMark');

    runTicks(game, DROP.warn - HANGER.tellBeforeDrop);

    expect(mark.roofY).toBe(ROOF.bottom);
    expect(sounds).toContain('gritTrickle');
    expect(game.particles.some((particle) => particle.kind === 'roofBat')).toBe(true);

    runTicks(game, HANGER.tellBeforeDrop);

    expect(mark.raider.ropeTop).toBe(ROOF.bottom);
    expect(mark.raider.y).toBeLessThan(ROOF.bottom + HANGER.hangsBelow + 4);
    runTicks(game, 60);
    expect(mark.dead).toBe(true);
    expect(mark.raider.airborne).toBe(false);
  });
});
