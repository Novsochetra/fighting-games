import { describe, expect, it } from 'vitest';
import { DERRICK } from '../../../src/data/derricks.js';
import { layoutDerricks } from '../../../src/data/missions/derricks-layout.js';
import { hangingBlock } from '../../../src/render/scene/derricks.js';
import { blockAt, createDerricks, updateDerricks } from '../../../src/sim/hazards/derrick-swing.js';
import { createLootGame } from '../../support/loot-game.js';

const BEAT = 200;
const RAISE = 43;
const SWAY = 14;
const HEAD = 48;
const TERRACE = 32;
const WRITTEN = { at: 200, top: 164, length: 127, reach: 48, beat: BEAT, wave: 1, last: 1 };

function gameWith(written) {
  const { game } = createLootGame();
  game.arena = { left: 0, right: 1000 };
  Object.assign(game.stage, { zoneIndex: 0, waveIndex: 0 });
  game.derricks = createDerricks(layoutDerricks([{ derricks: [written] }], [{ left: 100 }]));

  return { game, derrick: game.derricks[0] };
}

function run(game, ticks, each = () => {}) {
  for (let i = 0; i < ticks; i++) {
    updateDerricks(game);
    each(game.derricks[0]);
  }
}

const riseOf = (derrick) => derrick.y + WRITTEN.top - blockAt(derrick).y;

describe('a block that waits wound up', () => {
  it('hangs clear of every head till it is loosed, is let down to swing and wound up after it', () => {
    const { game, derrick } = gameWith({ ...WRITTEN, raise: RAISE });
    run(game, 10);
    expect(riseOf(derrick)).toBeGreaterThanOrEqual(TERRACE + HEAD);

    game.stage.waveIndex = 1;
    run(game, DERRICK.loosed + 1);
    expect(derrick.state).toBe('swinging');
    expect(riseOf(derrick)).toBeCloseTo(WRITTEN.top - WRITTEN.length, 0);

    run(game, BEAT);
    game.stage.waveIndex = 2;
    run(game, BEAT + 1);
    expect(riseOf(derrick)).toBeGreaterThanOrEqual(TERRACE + HEAD);

    run(game, BEAT * DERRICK.settle);
    expect(derrick.state).toBe('hung');
    expect(riseOf(derrick)).toBeCloseTo(WRITTEN.top - WRITTEN.length + RAISE);
  });

  it('is let down and wound up without a jump', () => {
    const { game, derrick } = gameWith({ ...WRITTEN, raise: RAISE, sway: SWAY });
    let before = null;
    const step = () => {
      const now = hangingBlock(derrick, game.tickCount++);
      if (before) {
        expect(Math.hypot(now.x - before.x, now.y - before.y), derrick.state).toBeLessThan(5);
      }

      before = now;
    };

    run(game, 60, step);
    game.stage.waveIndex = 1;
    run(game, DERRICK.loosed + BEAT, step);
    game.stage.waveIndex = 2;
    run(game, BEAT * DERRICK.settle + 400, step);
  });

  it('sways as far as it is written to on its rope, before its swing and after it', () => {
    const { derrick } = gameWith({ ...WRITTEN, raise: RAISE, sway: SWAY });
    const widest = () => {
      const xs = Array.from({ length: 300 }, (_, tick) => hangingBlock(derrick, tick).x);

      return [Math.min(...xs) - derrick.x, Math.max(...xs) - derrick.x];
    };

    expect(widest()).toEqual([-SWAY, SWAY]);

    Object.assign(derrick, { state: 'hung', time: 1000 });
    expect(widest()).toEqual([-SWAY, SWAY]);
  });
});
