import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PRESSURE_KING_MOVES } from '../../../src/data/enemies/moves/pressure-king-moves.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import { duelWithPressureKing, heal } from '../../support/pressure-king-duel.js';
import { drawsPressureKing } from '../../support/pressure-king-view.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;

describe("the Pressure King's painted steam, water and heat", () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each([
    ['kingPressure', ['kingSteamColumn', 'kingPuff', 'kingHeat']],
    ['kingCrusher', ['kingWave', 'kingSplash', 'kingHeat']],
    ['kingDrillRun', ['kingHeat', 'kingChip']],
    ['kingBombs', ['kingHeat', 'kingChip']],
    ['kingHarpoon', ['kingStreak']],
    ['kingFlood', ['kingSplash']],
  ])('is drawn on the pixel grid through %s', (name, strips) => {
    const game = duelWithPressureKing();
    const { draw, misses, drawn } = drawsPressureKing();
    game.boss.duel.roused = true;
    startMove(game, game.boss, name);
    for (let i = 0; i < moveLength(PRESSURE_KING_MOVES[name]); i++) {
      runTicks(game, 1);
      heal(game);
      draw(game);
    }

    expect([...new Set(misses)]).toEqual([]);
    expect(drawn()).toEqual(expect.arrayContaining(strips));
  });
});
