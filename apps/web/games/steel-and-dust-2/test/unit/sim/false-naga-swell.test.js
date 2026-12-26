import { describe, expect, it } from 'vitest';
import { ENEMY_MOVES } from '../../../src/data/enemies/enemy-moves.js';
import { swellOf } from '../../../src/sim/bosses/false-naga-swell.js';
import { runTicks } from '../../support/test-game.js';
import { itIsUp, playMove } from '../../support/false-naga-game.js';

function swellsOf(id, options) {
  const { game, boss } = itIsUp(options);
  playMove(game, boss, id, 1);
  const { move } = boss;
  const swells = [];
  while (boss.move === move) {
    runTicks(game, 1);
    const swell = swellOf(game, boss);
    if (swell) {
      swells.push({ x: swell.x, high: swell.high });
    }
  }

  return { game, boss, swells };
}

describe('the pool standing up over what comes out of it', () => {
  it('grows where the leap will break out, and is highest as it does', () => {
    const { game, boss, swells } = swellsOf('leapCall', { at: 'right', hero: 60 });
    const highs = swells.map(({ high }) => high);

    expect(highs.length).toBeGreaterThan(20);
    expect(highs).toEqual([...highs].sort((low, high) => low - high));
    expect(Math.max(...highs)).toBeGreaterThan(0.3);
    expect(boss.move.id).toBe('poolLeap');
    runTicks(game, 1);
    expect(Math.abs(swells[0].x - boss.pool.leap.from)).toBeLessThan(1);
  });

  it('is lower over a place it only comes up at', () => {
    const { swells } = swellsOf('deepGlide', { at: 'middle', hero: 60 });

    expect(Math.max(...swells.map(({ high }) => high))).toBeLessThan(
      ENEMY_MOVES.leapCall.swells.high,
    );
  });

  it('falls back again from what comes up through it, little by little', () => {
    const highs = swellsOf('deepGlide', { at: 'middle', hero: 60 }).swells.map(({ high }) => high);
    const { high } = ENEMY_MOVES.deepGlide.swells;
    const steps = highs.slice(1).map((next, i) => Math.abs(next - highs[i]));

    expect(Math.max(...highs)).toBe(high);
    expect(highs[highs.length - 1]).toBeLessThan(high / 6);
    expect(Math.max(...steps)).toBeLessThan(high / 6);
  });

  it('is gone as soon as nothing holds it up', () => {
    const { game, boss } = swellsOf('deepGlide', { at: 'middle', hero: 60 });
    runTicks(game, 3);

    expect(swellOf(game, boss)).toBeNull();
  });
});
