import { afterEach, describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { chinOf } from '../../../src/sim/bosses/ap-chin.js';
import { trailRibbon } from '../../../src/sim/bosses/ap-ribbon.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { apCourt } from '../../support/ap-court.js';

// the step of the court: the ground is 16 higher left of it
const STEP = 24;

let leave = () => {};
afterEach(() => leave());

const court = () => {
  const setting = apCourt();
  ({ leave } = setting);

  return setting;
};

const apAt = (x, own) => ({
  ...{ def: ENEMY_TYPES.ap, x, y: 120, vx: 0, vy: 0, facing: 1, scale: 1.5, animTime: 0 },
  ...{ state: 'idle', move: null, moveTime: 0, ai: {}, yielding: null },
  ...own,
});

const inMove = (id, moveTime) => ({ state: 'attack', move: ENEMY_MOVES[id], moveTime });
const lengthOf = ({ ribbon }) => {
  const end = ribbon[ribbon.length - 1];

  return Math.hypot(end.x - ribbon[0].x, end.y - ribbon[0].y);
};

describe('the ribbon of her light', () => {
  // the touch of light at its end hung in the air, over the step her face was still above
  it('ends on the ground under its own end, not under her face', () => {
    const { game, left } = court();
    const x = left + STEP - 4;
    const ribbon = Array.from({ length: 12 }, (_, i) => ({ x: x + 14, y: 130 + i * 4 }));
    const boss = apAt(x, { ribbon });
    trailRibbon(game, boss);

    const [low, high] = [groundAt(game.terrain, x + 14), groundAt(game.terrain, x)];
    expect(low - high).toBe(16);
    expect(boss.ribbonFloor).toBe(low);
  });

  // it lay level before her face like a tongue as she backed away
  it('never lies far ahead of her chin while she backs off to lash', () => {
    const { game, left } = court();
    const boss = apAt(left + 150, inMove('hairLash', 0));
    for (; boss.moveTime < 60; boss.moveTime++) {
      Object.assign(boss, { x: boss.x - 1.7, y: boss.y + 1 });
      trailRibbon(game, boss);

      const chin = chinOf(boss);
      expect(Math.max(...boss.ribbon.map(({ x }) => x - chin.x))).toBeLessThanOrEqual(6.01);
    }
  });

  it('draws in little by little out of a swoop', () => {
    const { game, left } = court();
    const { startup, active, recovery } = ENEMY_MOVES.apSwoop;
    const boss = apAt(left, inMove('apSwoop', startup));
    for (; boss.moveTime < startup + active; boss.moveTime++) {
      boss.x += 5;
      trailRibbon(game, boss);
    }

    Object.assign(boss, inMove('apSwoop', startup + active + recovery));
    Object.assign(boss, { state: 'idle', move: null });
    let long = lengthOf(boss);
    expect(long).toBeGreaterThan(60);
    for (let i = 0; i < 40; i++) {
      trailRibbon(game, boss);
      expect(long - lengthOf(boss), `tick ${i}`).toBeLessThan(2.5);
      long = lengthOf(boss);
    }
  });

  // it knotted over her mouth as she turned about, sank or let go of a move
  it('never comes up over her chin, whatever she does', () => {
    const { game, left } = court();
    const boss = apAt(left + 150);
    const ways = [
      { vx: 0, vy: 3.4 },
      { vx: 3, vy: 3.4 },
      { vx: -3, vy: 0 },
      { vx: 0, vy: 2, ...inMove('hairLash', 8) },
      { vx: 2, vy: -3, ...inMove('hairLash', 60) },
    ];

    for (let tick = 0; tick < 200; tick++) {
      Object.assign(boss, { state: 'idle', move: null }, ways[Math.floor(tick / 12) % ways.length]);
      Object.assign(boss, { x: boss.x + boss.vx, y: boss.y + boss.vy });
      boss.facing = tick % 40 < 20 ? 1 : -1;
      trailRibbon(game, boss);

      const chin = chinOf(boss);
      [2, 5, 8, 11].forEach((under, i) => {
        expect(boss.ribbon[i].y - chin.y, `link ${i} at ${tick}`).toBeGreaterThanOrEqual(
          under - 0.01,
        );
      });
    }
  });

  // it was left in a hook before her as she fell away from it
  it('lies out behind her along her way down from the first ticks of a dive', () => {
    const { game, left } = court();
    const { startup } = ENEMY_MOVES.apSwoop;
    const boss = apAt(left + 100, inMove('apSwoop', 0));
    for (let tick = 0; tick < 30; tick++) {
      trailRibbon(game, boss);
    }

    Object.assign(boss, inMove('apSwoop', startup));
    boss.ai.swoop = { falls: 1 };
    for (let tick = 0; tick < 12; tick++, boss.moveTime++) {
      Object.assign(boss, { x: boss.x + 5, y: boss.y + 5 });
      trailRibbon(game, boss);
    }

    const chin = chinOf(boss);
    const end = boss.ribbon[boss.ribbon.length - 1];
    expect(chin.x - end.x).toBeGreaterThan(40);
    expect(chin.y - end.y).toBeGreaterThan(30);
  });

  it('hangs from her chin as the picture that shows has it', () => {
    const calm = chinOf(apAt(200));
    const caught = chinOf(apAt(200, inMove('apCaught', 1)));
    expect(caught.x).toBeGreaterThan(calm.x + 4);
    expect(chinOf(apAt(200, { facing: -1 })).x).toBeCloseTo(400 - calm.x);
  });
});
