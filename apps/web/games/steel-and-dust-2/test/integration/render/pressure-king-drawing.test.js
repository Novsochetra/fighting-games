import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { PRESSURE_KING_MOVES } from '../../../src/data/enemies/moves/pressure-king-moves.js';
import { moveLength } from '../../../src/data/moves/define-move.js';
import { drawOrder } from '../../../src/render/fighters/draw-order.js';
import { drawPilot } from '../../../src/render/fighters/pressure-king/draw-loose.js';
import { knockOut } from '../../../src/sim/combat/knock-out.js';
import { startMove } from '../../../src/sim/fighters/actions.js';
import {
  duelWithPressureKing,
  heal,
  meetPressureKing,
  runUntil,
} from '../../support/pressure-king-duel.js';
import { drawsPressureKing } from '../../support/pressure-king-view.js';
import { seededRandom } from '../../support/seeded-random.js';
import { runTicks } from '../../support/test-game.js';

const originalRandom = Math.random;

describe('the Pressure King as he is drawn', () => {
  beforeEach(() => {
    Math.random = seededRandom(5);
  });
  afterEach(() => {
    Math.random = originalRandom;
  });

  it.each(Object.keys(PRESSURE_KING_MOVES))('keeps to the pixel grid through %s', (name) => {
    const wakes = name === 'kingWake';
    const game = wakes ? meetPressureKing() : duelWithPressureKing();
    const { draw, misses, counts } = drawsPressureKing();
    if (!wakes) {
      game.boss.duel.roused = true;
      startMove(game, game.boss, name);
    }

    for (let i = 0; i < moveLength(PRESSURE_KING_MOVES[name]); i++) {
      runTicks(game, 1);
      heal(game);
      draw(game);
    }

    expect([...new Set(misses)]).toEqual([]);
    expect(counts.draws).toBeGreaterThan(0);
  });

  it('keeps to it to the end, as his pilot flies off', () => {
    const game = duelWithPressureKing();
    const { draw, misses } = drawsPressureKing();
    game.boss.hp = 0;
    knockOut(game, game.boss, 1);
    runUntil(game, () => {
      draw(game);

      return game.boss.yielding?.phase === 'rest';
    });

    expect([...new Set(misses)]).toEqual([]);
  });

  // a bright disc round him hid him, and dots laid on his eyes were not his own
  it('lays nothing on his pilot but his own picture', () => {
    const fills = [];
    const painter = { context: { fillRect: (...box) => fills.push(box) } };
    for (const isInBubble of [false, true]) {
      const pilot = { x: 200, y: 176, facing: 1, frame: 0, isInBubble };
      drawPilot(painter, { ready: {} }, { duel: { pilot, time: 8 } });
    }

    expect(fills).toEqual([]);
  });

  it('is behind the heroes once he is beaten', () => {
    const game = duelWithPressureKing();
    game.boss.hp = 0;
    knockOut(game, game.boss, 1);
    runUntil(game, () => Boolean(game.boss.yielding));

    expect(drawOrder(game.fighters)[0]).toBe(game.boss);
  });
});
