import { describe, expect, it } from 'vitest';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';

const SPRITE = {
  strips: {
    idle: { row: 0, frames: 4 },
    walk: { row: 1, frames: 8 },
    attack: { row: 2, frames: 9, strike: 4 },
    hurt: { row: 3, frames: 4 },
    ko: { row: 4, frames: 9 },
    slam: { row: 5, frames: 9, strike: 5 },
    charge: { row: 6, frames: 8 },
    horn: { row: 7, frames: 4, strike: 2 },
  },
};
const MOVE = { id: 'punch', startup: 20, active: 4, recovery: 20 };
// a move's tick counts on once the tick is played: the frame drawn after tick `tick` of a move
const after = (tick) => tick + 1;

function fighter(fields) {
  return {
    state: 'idle',
    animTime: 0,
    spriteName: null,
    spriteStart: 0,
    walkDirection: 1,
    vy: 0,
    ...fields,
  };
}

describe('enemyAnimation', () => {
  it('loops the idle strip and restarts it when the state changes', () => {
    const enemy = fighter({ animTime: 100 });
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['idle', 0]);
    enemy.animTime = 100 + 9 * 5;
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['idle', 1]);
  });

  it('goes up and comes down on frames of its own where its type names a strip for the air', () => {
    const up = fighter({ state: 'air', vy: -3, def: { airStrip: 'horn' } });
    expect(enemyAnimation(up, SPRITE)).toEqual(['horn', 0]);
    expect(enemyAnimation({ ...up, vy: 2 }, SPRITE)).toEqual(['horn', 1]);
    expect(enemyAnimation({ ...up, vy: 2, dropping: true }, SPRITE)).toEqual(['horn', 1]);
    expect(enemyAnimation({ ...up, def: {} }, SPRITE)).toEqual(['walk', 1]);
  });

  it('plays the walk backwards while backing off', () => {
    const enemy = fighter({ state: 'walk', walkDirection: -1 });
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['walk', 7]);
  });

  it('winds up toward the strike frame, holds it while the hitbox is out, then recovers', () => {
    const enemy = fighter({ state: 'attack', move: MOVE, moveTime: after(10) });
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['attack', 2]);
    enemy.moveTime = after(21);
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['attack', 4]);
    enemy.moveTime = after(43);
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['attack', 8]);
  });

  it("uses a move's own strip when the sheet has one", () => {
    const enemy = fighter({ state: 'attack', move: { ...MOVE, id: 'slam' }, moveTime: after(20) });
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['slam', 5]);
  });

  it('plays a move on the strip its body names for it instead (`strips`)', () => {
    const move = { ...MOVE, id: 'slam' };
    const def = { strips: { slam: 'horn' } };
    const enemy = fighter({ state: 'attack', def, move, moveTime: after(20) });

    expect(enemyAnimation(enemy, SPRITE)).toEqual(['horn', 2]);
  });

  it('cycles the charge strip for as long as the rush lasts', () => {
    const charge = { id: 'charge', startup: 10, active: 40, recovery: 10, sustain: true };
    const enemy = fighter({ state: 'attack', move: charge, moveTime: after(10 + 4 * 9) });
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['charge', 1]);
  });

  it('keeps a lunge running from its strike frame to the end of the strip', () => {
    const sprite = { strips: { ...SPRITE.strips, lunge: { row: 7, frames: 9, strike: 5 } } };
    const lunge = { id: 'lunge', startup: 10, active: 40, recovery: 10, sustain: true };
    const enemy = fighter({ state: 'attack', move: lunge, moveTime: after(10 + 4 * 5) });
    expect(enemyAnimation(enemy, sprite)).toEqual(['lunge', 6]);
  });

  it('draws the strike frame on the tick its hitbox comes out, not a tick before', () => {
    const enemy = fighter({ state: 'attack', move: MOVE, moveTime: after(MOVE.startup - 1) });
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['attack', 3]);
    enemy.moveTime = after(MOVE.startup);
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['attack', 4]);
  });

  it('holds the strike of a rush that has no strip of its own', () => {
    const pounce = { id: 'pounce', startup: 10, active: 40, recovery: 10, sustain: true };
    const enemy = fighter({ state: 'attack', move: pounce, moveTime: 30 });
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['attack', 4]);
  });

  it('hops on the walk strip, knee up on the way up and striding on the way down', () => {
    expect(enemyAnimation(fighter({ state: 'air', vy: -4 }), SPRITE)).toEqual(['walk', 1]);
    expect(enemyAnimation(fighter({ state: 'air', vy: 2 }), SPRITE)).toEqual(['walk', 0]);
  });

  it('flies through the air frames of the knock-out strip by vertical speed', () => {
    expect(enemyAnimation(fighter({ state: 'juggle', vy: -3 }), SPRITE)).toEqual(['ko', 1]);
    expect(enemyAnimation(fighter({ state: 'juggle', vy: 2 }), SPRITE)).toEqual(['ko', 4]);
  });

  it('lands and lies still, then gets up by playing the landing backwards', () => {
    const enemy = fighter({ state: 'down', animTime: 50 });
    enemyAnimation(enemy, SPRITE);
    enemy.animTime = 200;
    expect(enemyAnimation(enemy, SPRITE)).toEqual(['ko', 8]);
    expect(enemyAnimation(fighter({ state: 'getup', stateTime: 0 }), SPRITE)).toEqual(['ko', 8]);
    expect(enemyAnimation(fighter({ state: 'getup', stateTime: 15 }), SPRITE)).toEqual(['ko', 5]);
  });

  it('springs as he falls dead no further back than the frame his sheet names for it', () => {
    const dead = fighter({ state: 'ko', airborne: true, vy: -1.8 });
    const sprung = { ...dead, koBounced: true };
    const sheet = { ...SPRITE, springFrame: 2 };

    expect(enemyAnimation(dead, sheet)).toEqual(['ko', 1]);
    expect(enemyAnimation(sprung, sheet)).toEqual(['ko', 2]);
    expect(enemyAnimation({ ...sprung, vy: 2 }, sheet)).toEqual(['ko', 4]);
    expect(enemyAnimation(sprung, SPRITE)).toEqual(['ko', 1]);
  });

  it('gets up through every frame of the landing and then the crouches its sheet names', () => {
    const sheet = { ...SPRITE, rise: ['attack', 3, 1] };
    const played = Array.from({ length: 16 }, (_, stateTime) =>
      enemyAnimation(fighter({ state: 'getup', stateTime }), sheet).join(' '),
    );

    expect([...new Set(played)]).toEqual(['ko 8', 'ko 7', 'ko 6', 'ko 5', 'attack 3', 'attack 1']);
    expect(played.slice(-6)).toEqual([...Array(3).fill('attack 3'), ...Array(3).fill('attack 1')]);
  });

  it('walks a beaten lion home on its feet, and leaves it stone with its garland on', () => {
    const lion = { ...SPRITE, strips: { ...SPRITE.strips, stone: { row: 7, frames: 7 } } };
    const enemy = fighter({ state: 'ko', animTime: 0, resting: { step: 'walk' } });
    expect(enemyAnimation(enemy, lion)[0]).toBe('walk');

    enemy.resting = { step: 'hop', time: 0 };
    expect(enemyAnimation(enemy, lion)).toEqual(['pounce', 1]);

    enemy.resting.time = 20;
    expect(enemyAnimation(enemy, lion)).toEqual(['pounce', 6]);

    enemy.resting = { step: 'sit' };
    expect(enemyAnimation(enemy, lion)).toEqual(['stone', 0]);

    enemy.animTime = 500;
    expect(enemyAnimation(enemy, lion)).toEqual(['stone', 6]);
  });

  it("plays a move's own strip on its timeline, holding each frame until the next one starts", () => {
    const move = { id: 'horn', startup: 10, active: 30, recovery: 10, frameAt: [0, 5, 10, 40] };
    const frameAt = (moveTime) =>
      enemyAnimation(fighter({ state: 'attack', move, moveTime: after(moveTime) }), SPRITE);
    expect(frameAt(0)).toEqual(['horn', 0]);
    expect(frameAt(4)).toEqual(['horn', 0]);
    expect(frameAt(5)).toEqual(['horn', 1]);
    expect(frameAt(39)).toEqual(['horn', 2]);
    expect(frameAt(49)).toEqual(['horn', 3]);
  });

  it('falls back to the attack strip when the sheet has no strip for a timed move', () => {
    const move = { id: 'warHorn', startup: 10, active: 4, recovery: 10, frameAt: [0, 5] };
    expect(enemyAnimation(fighter({ state: 'attack', move, moveTime: 12 }), SPRITE)[0]).toBe(
      'attack',
    );
  });
});
