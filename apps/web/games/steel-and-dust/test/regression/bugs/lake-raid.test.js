import { describe, expect, it } from 'vitest';
import { LAKE } from '../../../src/data/boats.js';
import { GYRO } from '../../../src/data/lake-hazards.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createFences, strikeFence, updateFences } from '../../../src/sim/hazards/fences.js';
import { dropBomb, updateBombs } from '../../../src/sim/hazards/gyro-bombs.js';
import { createChaseGame } from '../../support/lake-game.js';
import { createLootGame } from '../../support/loot-game.js';

// the HUD's boxes run down to row 36 of the view
const HUD_BOTTOM = 36;

describe('the lake raid, as first built', () => {
  it('splashes a bomb into the lake at the surface, not down at its bed out of sight', () => {
    const { game, deck } = createChaseGame();
    dropBomb(game, { x: deck.x - 14, y: 176 });

    for (let i = 0; i < 40 && game.lakeRaid.bombs.length; i++) {
      updateBombs(game);
    }

    expect(game.lakeRaid.rings[0].y).toBe(LAKE.level);
  });

  it("never plays the blast painting's last frame, a dark puff that read as a bomb on the deck", () => {
    expect(LAKE_SPRITES.blast.frames).toBe(4);
  });

  it('flies the gyrocopter below the HUD', () => {
    expect(GYRO.y - LAKE_SPRITES.gyro.anchorY).toBeGreaterThanOrEqual(HUD_BOTTOM);
  });

  it('lays the market pier with its deck, not its mooring post, on the bank', () => {
    const tonleSap = MISSIONS.find((mission) => mission.theme === 'tonleSap');
    const lake = tonleSap.terrain.water.find((span) => span.lake);
    const pier = tonleSap.landings.find((landing) => landing.kind === 'pierMarket');

    expect(LAKE_SPRITES.pierMarket.anchorX).toBe(243);
    expect(pier.x).toBe(lake.from);
  });

  it('breaks the fence only after three separate blows, not three ticks of one swing', () => {
    const { game } = createLootGame();
    game.fences = createFences([{ x: 200, y: 184 }]);
    for (let i = 0; i < 6; i++) {
      strikeFence(game, game.fences[0]);
      updateFences(game);
    }

    expect(game.fences[0].hits).toBe(1);
  });
});
