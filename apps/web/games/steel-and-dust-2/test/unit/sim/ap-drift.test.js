import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { comeToRest, trailHair } from '../../../src/sim/bosses/ap-drift.js';
import { isTurning, turnTo } from '../../../src/sim/bosses/ap-turning.js';
import { enemyAnimation } from '../../../src/sim/enemy-animation.js';

const sprite = ENEMY_SPRITES[ENEMY_TYPES.ap.sprite];

const adrift = (own = {}) => ({
  ...{ def: ENEMY_TYPES.ap, x: 200, y: 110, vx: 0, facing: 1, animTime: 100 },
  ...{ state: 'walk', move: null, moveTime: 0, yielding: null, ai: {}, spriteName: null },
  ...own,
});

function drawn(boss, ticks) {
  return Array.from({ length: ticks }, () => {
    boss.animTime++;
    trailHair(boss);

    return enemyAnimation(boss, sprite);
  });
}

const namesOf = (frames) => frames.map(([name, frame]) => (name === 'setOff' ? frame : name));
const inTurn = (names) => names.filter((name, i) => name !== names[i - 1]);

describe("the Ap's hair as she drifts", () => {
  it('hangs while she is still or drifts back, and streams only the way she looks', () => {
    for (const vx of [0, 0.3, -0.6, -3]) {
      expect(inTurn(namesOf(drawn(adrift({ vx }), 60)))).toEqual(['idle']);
    }

    expect(namesOf(drawn(adrift({ vx: 1.2 }), 60)).at(-1)).toBe('walk');
    expect(namesOf(drawn(adrift({ vx: -1.2, facing: -1 }), 60)).at(-1)).toBe('walk');
  });

  it('goes through both frames between as she sets off, and back through them as she stops', () => {
    const boss = adrift({ vx: 2 });
    expect(inTurn(namesOf(drawn(boss, 40)))).toEqual([0, 1, 'walk']);

    boss.vx = 0;
    const names = namesOf(drawn(boss, 40));
    expect(inTurn(names)).toEqual([1, 0, 'idle']);
    expect(names.filter((name) => name === 1)).toHaveLength(4);
    expect(names.filter((name) => name === 0)).toHaveLength(4);
  });

  it('falls before she gets to where her move starts', () => {
    const boss = adrift({ vx: 2.4 });
    drawn(boss, 30);
    comeToRest(boss, 20);
    expect(namesOf(drawn(boss, 12)).at(-1)).toBe('idle');
  });

  it('trails out of a swoop, and hangs after a blow', () => {
    const swoop = ENEMY_MOVES.apSwoop;
    const boss = adrift({ state: 'attack', move: swoop, moveTime: swoop.startup + 5 });
    drawn(boss, 1);
    Object.assign(boss, { state: 'walk', move: null, vx: -2 });
    expect(inTurn(namesOf(drawn(boss, 20)))).toEqual([1, 0, 'idle']);

    drawn(Object.assign(boss, { vx: 2 }), 30);
    drawn(Object.assign(boss, { state: 'hurt' }), 1);
    expect(namesOf(drawn(Object.assign(boss, { state: 'idle' }), 1))).toEqual(['idle']);
  });

  it('lies along her way down while she falls steeply, and streams level as she skims out', () => {
    const { startup } = ENEMY_MOVES.apSwoop;
    const falling = (falls, since) =>
      drawn(
        adrift({
          ...{ state: 'attack', move: ENEMY_MOVES.apSwoop, moveTime: startup + since },
          ai: { swoop: { falls } },
        }),
        1,
      )[0];

    expect([1, 5, 9, 13].map((since) => falling(1.2, since))).toEqual([
      expect.arrayContaining(['plunge']),
      expect.arrayContaining(['plunge']),
      expect.arrayContaining(['plunge']),
      expect.arrayContaining(['plunge']),
    ]);
    expect(new Set([0, 4, 8].map((since) => falling(1.2, since)[1]))).toEqual(new Set([0, 1, 2]));
    expect(falling(0.4, 5)[0]).toBe('apSwoop');
    expect(falling(1.2, -10)[0]).toBe('apSwoop');
  });

  it('comes to rest in the first frame of a move that caught it on its way', () => {
    const boss = adrift({ vx: 2 });
    drawn(boss, 30);
    Object.assign(boss, { state: 'attack', move: ENEMY_MOVES.apWisps, moveTime: 1 });
    expect(inTurn(namesOf(drawn(boss, 12)))).toEqual([1, 0, 'apWisps']);
  });
});

describe('the Ap turning round', () => {
  it('waits till her hair hangs, and turns at once when it does', () => {
    const boss = adrift();
    turnTo(boss, { x: 100 });
    expect(boss.facing).toBe(-1);

    Object.assign(boss, { vx: -2 });
    drawn(boss, 30);
    let ticks = 0;
    for (; boss.facing === -1 && ticks < 30; ticks++) {
      turnTo(boss, { x: 300 });
      expect(isTurning(boss)).toBe(boss.facing === -1);
      drawn(boss, 1);
    }

    expect(boss.facing).toBe(1);
    expect(ticks).toBeGreaterThan(8);
    expect(ticks).toBeLessThan(15);
  });

  it('shows her face from the front for a few ticks, and only as she drifts or makes ready', () => {
    const boss = adrift();
    turnTo(boss, { x: 100 });
    const shown = drawn(boss, 10);
    const turning = shown.filter(([strip]) => strip === 'turn').map(([, frame]) => frame);
    expect(turning).toEqual([0, 0, 1, 1, 1]);
    expect(shown[9][0]).toBe('idle');

    turnTo(boss, { x: 300 });
    Object.assign(boss, { state: 'hurt' });
    expect(drawn(boss, 1)[0][0]).toBe('hurt');
  });

  it('does not turn back in the middle of it', () => {
    const boss = adrift();
    turnTo(boss, { x: 100 });
    drawn(boss, 3);
    turnTo(boss, { x: 300 });
    expect(boss.facing).toBe(-1);

    drawn(boss, 4);
    turnTo(boss, { x: 300 });
    expect(boss.facing).toBe(1);
  });
});

describe('the frames of her yielding', () => {
  const beaten = (phase, since) => {
    const boss = adrift({ state: 'ko', animTime: 400, yielding: { phase, since, time: 0 } });
    drawn(boss, 30);

    return enemyAnimation(boss, sprite);
  };
  const { ticks } = ENEMY_TYPES.ap.yields;
  const last = sprite.strips.yield.frames - 1;

  it('play her strip through once and stay on its last', () => {
    expect([0, ticks / 2, ticks - 1].map((since) => beaten('drift', since))).toEqual([
      ['yield', 0],
      ['yield', (last + 1) / 2],
      ['yield', last],
    ]);
    expect(beaten('rest', 0)).toEqual(['yield', last]);
  });
});
