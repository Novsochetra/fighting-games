import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../../src/data/enemies/enemy-moves.js';
import { breathOf, trembleOf } from '../../../../src/render/fighters/false-naga-breath.js';

const fighter = (state) => ({ pool: { sunk: 0 }, moveTime: 0, ...state });
const over = (state, ticks = 80) =>
  Array.from({ length: ticks }, (_, tick) => breathOf(fighter(state), tick));
const shaken = (state, ticks = 12) =>
  new Set(Array.from({ length: ticks }, (_, tick) => trembleOf(fighter(state), tick)));

const STILL = new Set([0]);

describe('how the pool carries the False Naga', () => {
  it('is up and down a pixel, in whole ones', () => {
    expect(new Set(over({}))).toEqual(new Set([-1, 0, 1]));
  });

  it('sinks a pixel and comes up again as it holds still before a blow', () => {
    for (const id of ['falseNagaBite', 'falseNagaPeck', 'bladeTail']) {
      const move = ENEMY_MOVES[id];
      const deep = Array.from({ length: move.startup }, (_, moveTime) =>
        breathOf(fighter({ move, moveTime }), 0),
      );

      expect(deep.filter((down) => down === 1).length, id).toBeGreaterThanOrEqual(8);
      expect([deep[move.startup - 1], Math.max(...deep)], id).toEqual([0, 1]);
    }
  });

  it('is held while its blades or its neck lie on the stones, as it leaps, goes under or breaks', () => {
    const move = ENEMY_MOVES.bladeTail;

    expect(new Set(over({ move, moveTime: move.slaps + 2 }))).toEqual(STILL);
    expect(new Set(over({ pool: { sunk: 0, lean: { isHeld: true } } }))).toEqual(STILL);
    expect(new Set(over({ pool: { sunk: 0, leap: {} } }))).toEqual(STILL);
    expect(new Set(over({ pool: { sunk: 40 } }))).toEqual(STILL);
    expect(new Set(over({ yielding: { phase: 'falseNagaLies', time: 4 } }))).toEqual(STILL);
  });
});

describe('how it shakes', () => {
  const at = (id, moveTime) => ({ state: 'attack', move: ENEMY_MOVES[id], moveTime });

  it('a pixel to each side just before it bites and before its tail falls, and not before that', () => {
    for (const id of ['falseNagaBite', 'bladeTail']) {
      const { startup } = ENEMY_MOVES[id];

      expect(shaken(at(id, startup - 4)), id).toEqual(new Set([-1, 1]));
      expect(shaken(at(id, startup - 25)), id).toEqual(STILL);
      expect(shaken(at(id, startup + 2)), id).toEqual(STILL);
    }
  });

  it('before each time the water stands up as it overloads', () => {
    for (const beat of ENEMY_MOVES.overload.columns.beats) {
      expect(shaken(at('overload', beat - 3))).toEqual(new Set([-1, 1]));
      expect(shaken(at('overload', beat + 6))).toEqual(STILL);
    }
  });

  it('with each jolt as it breaks, and lies still in the end', () => {
    expect(shaken({ yielding: { phase: 'falseNagaJolts', time: 3 } })).toEqual(new Set([-1, 1]));
    expect(shaken({ yielding: { phase: 'falseNagaLies', time: 3 } })).toEqual(STILL);
  });

  it('never as it stands and waits', () => {
    expect(shaken({ state: 'idle', move: null })).toEqual(STILL);
  });
});
