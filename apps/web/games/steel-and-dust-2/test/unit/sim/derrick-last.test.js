import { describe, expect, it } from 'vitest';
import { DERRICK } from '../../../src/data/derricks.js';
import { layoutDerricks } from '../../../src/data/missions/derricks-layout.js';
import { createDerricks, updateDerricks } from '../../../src/sim/hazards/derrick-swing.js';
import { createLootGame } from '../../support/loot-game.js';

const BEAT = 200;
const WRITTEN = { at: 200, top: 172, length: 134, reach: 52, beat: BEAT, wave: 1 };

function gameWith(written) {
  const { game } = createLootGame();
  game.arena = { left: 0, right: 1000 };
  Object.assign(game.stage, { zoneIndex: 0, waveIndex: 1 });
  game.derricks = createDerricks(layoutDerricks([{ derricks: [written] }], [{ left: 100 }]));

  return { game, derrick: game.derricks[0] };
}

function run(game, ticks) {
  for (let i = 0; i < ticks; i++) {
    updateDerricks(game);
  }
}

describe('a derrick that swings for some of the waves only', () => {
  it('dies away as the wave after its last one comes', () => {
    const { game, derrick } = gameWith({ ...WRITTEN, last: 1 });
    run(game, DERRICK.loosed + BEAT);
    expect(derrick.state).toBe('swinging');

    game.stage.waveIndex = 2;
    run(game, 1);
    expect(derrick.state).toBe('settling');

    run(game, BEAT * DERRICK.settle + 1);
    expect(derrick.state).toBe('hung');
  });

  it('swings on to the end of its zone when no last wave is written', () => {
    const { game, derrick } = gameWith(WRITTEN);
    run(game, DERRICK.loosed + BEAT);
    game.stage.waveIndex = 5;
    run(game, BEAT);

    expect(derrick).not.toHaveProperty('last');
    expect(derrick.state).toBe('swinging');
  });
});
