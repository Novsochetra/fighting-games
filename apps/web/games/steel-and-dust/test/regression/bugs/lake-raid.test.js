import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { LAKE } from '../../../src/data/boats.js';
import { GYRO } from '../../../src/data/lake-hazards.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createFences, strikeFence, updateFences } from '../../../src/sim/hazards/fences.js';
import { dropBomb, updateBombs } from '../../../src/sim/hazards/gyro-bombs.js';
import { createChaseGame } from '../../support/lake-game.js';
import { createLootGame } from '../../support/loot-game.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const LAKE_ART = join(import.meta.dirname, '../../../assets/sprites/lake');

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
    const { anchorX, anchorY } = LAKE_SPRITES.pierMarket;
    const art = readPngAlpha(join(LAKE_ART, LAKE_SPRITES.pierMarket.file));

    expect(art.alpha(anchorX, anchorY - 2)).toBe(255);
    expect(art.alpha(anchorX + 2, anchorY - 2)).toBe(0);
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

  it('lets a hero set down far past the fence stay there, never pulling it back across the road', () => {
    const { game } = createLootGame();
    game.fences = createFences([{ x: 200, y: 184 }]);
    game.player.x = 120;
    updateFences(game);

    game.player.x = 900;
    updateFences(game);

    expect(game.player.x).toBe(900);
  });
});
