import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { catchOnThorns } from '../../../src/sim/bosses/ap-thorns.js';
import { hurtBox } from '../../../src/sim/combat/boxes.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { continueRun } from '../../../src/sim/stage/flow.js';
import { reviveHero } from '../../../src/sim/stage/revive.js';
import { apCourt } from '../../support/ap-court.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

// Bug: a hero who falls and gets up again throws back every raider near him, and the Ap was thrown
// like the rest: into a tumble that only the ground ends. She never lands, so she hung over the court
// for the rest of the fight and let him strike her down
const originalRandom = Math.random;
const COMES = 360;
const FIVE_SECONDS = 300;

let leave = () => {};
beforeEach(() => {
  Math.random = seededRandom(11);
});
afterEach(() => {
  Math.random = originalRandom;
  leave();
});

function metAp(options) {
  const setting = apCourt({ at: 192, ...options });
  ({ leave } = setting);
  runTicks(setting.game, COMES);

  return { ...setting, boss: setting.game.boss };
}

// what she sets out to do in the five seconds after
function movesAfter(game, boss) {
  const made = [];
  let last = boss.move;
  for (let i = 0; i < FIVE_SECONDS; i++) {
    runTicks(game, 1);
    if (boss.move && boss.move !== last) {
      made.push(boss.move.id);
    }

    last = boss.move;
  }

  return made;
}

describe('the Ap, once a hero has fallen beside her and got up', () => {
  it('fights on when a lone hero goes on with the run', () => {
    const { game, left, boss } = metAp();
    knockOut(game, game.player, 1);
    for (let i = 0; i < 600 && game.mode === 'play'; i++) {
      runTicks(game, 1);
    }

    expect(game.mode).toBe('over');
    Object.assign(boss, { x: game.player.x + 40 });
    expect(boss.x - left).toBeGreaterThan(0);
    continueRun(game);
    expect(boss.move).toBeNull();
    expect(boss.vx).toBeGreaterThan(0);
    expect(movesAfter(game, boss)).not.toEqual([]);
  });

  it('fights on when one of two gets up on a shared life', () => {
    const { game, boss } = metAp({ partner: 'ember' });
    game.player.invincible = 1e9;
    Object.assign(boss, { x: game.partner.x + 40 });
    boss.ai.turn = null;
    knockOut(game, game.partner, 1);
    for (let i = 0; i < 600 && game.partner.state !== 'getup'; i++) {
      Object.assign(boss, { x: game.partner.x + 40 });
      runTicks(game, 1);
    }

    expect(game.partner.state).toBe('getup');
    expect(movesAfter(game, boss)).not.toEqual([]);
  });

  // the falls of a real fight: two who only stand there, struck down one after the other
  it.each([1, 2, 3])('fights on through the shared lives of two (%i)', (seed) => {
    Math.random = seededRandom(seed);
    const { game, boss } = metAp({ partner: 'ember' });
    const lives = game.lives;
    let quiet = 0;
    let longest = 0;
    for (let i = 0; i < 9000 && game.mode === 'play'; i++) {
      runTicks(game, 1);
      quiet = boss.move ? 0 : quiet + 1;
      longest = Math.max(longest, quiet);
    }

    expect(game.lives).toBeLessThan(lives - 1);
    expect(longest).toBeLessThan(FIVE_SECONDS);
  });

  it.each([
    ['apSwoop', 20],
    ['apSwoop', 46],
    ['hairLash', 20],
    ['apWisps', 20],
    ['lightsOut', 10],
    ['lightsOut', 90],
    ['stoneFall', 60],
    ['falseLights', 30],
    ['apCaught', 60],
    ['apFound', 60],
  ])('fights on from out of %s at tick %i', (id, tick) => {
    const { game, boss } = metAp();
    if (id === 'apCaught') {
      catchOnThorns(game, boss, game.fences[0]);
    } else {
      startMove(game, boss, id);
    }

    runTicks(game, tick);
    boss.ai.steadyUntil = game.tickCount + 100;
    Object.assign(game.player, { x: boss.x - 40 });
    reviveHero(game, game.player);

    expect(boss.state).toBe('hurt');
    expect(movesAfter(game, boss)).not.toEqual([]);
  });

  it.each([
    ['lightsOut', 40],
    ['falseLights', 120],
  ])('is left alone while her light is out, as nothing can touch her then (%s)', (id, tick) => {
    const { game, boss } = metAp();
    startMove(game, boss, id);
    runTicks(game, tick);
    expect(hurtBox(boss)).toBeNull();
    Object.assign(game.player, { x: boss.x - 40 });
    reviveHero(game, game.player);
    runTicks(game, 1);
    expect(boss.move.id).toBe(id);

    while (boss.move) {
      runTicks(game, 1);
    }

    expect(movesAfter(game, boss)).not.toEqual([]);
  });

  it('bears as much on the next thorns as on those she was swept off', () => {
    const { game, boss } = metAp();
    catchOnThorns(game, boss, game.fences[0]);
    runTicks(game, 5);
    boss.hp -= boss.maxHp * 0.1;
    Object.assign(game.player, { x: boss.x - 40 });
    reviveHero(game, game.player);
    runTicks(game, 40);

    boss.hp -= boss.maxHp * 0.1;
    catchOnThorns(game, boss, game.fences[1]);
    runTicks(game, 60);
    expect(boss.move.id).toBe('apCaught');
    expect(boss.moveTime).toBeLessThan(80);
  });
});

describe('the Ap, thrown by anything else that throws raiders', () => {
  it('rights herself in the air', () => {
    const { game, boss } = metAp();
    Object.assign(boss, { move: null, state: 'juggle', airborne: true, vy: -3 });
    runTicks(game, 1);
    expect(boss).toMatchObject({ state: 'idle', airborne: false });

    Object.assign(boss, { state: 'air', airborne: true });
    runTicks(game, 1);
    expect(boss).toMatchObject({ state: 'idle', airborne: false });
  });
});
