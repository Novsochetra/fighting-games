import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { LAKE } from '../../../src/data/boats.js';
import { GYRO } from '../../../src/data/lake-hazards.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { createFences, strikeFence, updateFences } from '../../../src/sim/hazards/fences.js';
import { batBomb, dropBomb, updateBombs } from '../../../src/sim/hazards/gyro-bombs.js';
import { launchGyro, updateGyro } from '../../../src/sim/hazards/gyro.js';
import { createChaseGame } from '../../support/lake-game.js';
import { createLootGame } from '../../support/loot-game.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const LAKE_ART = join(import.meta.dirname, '../../../assets/sprites/lake');

// the HUD's boxes run down to row 36 of the view
const HUD_BOTTOM = 36;

// the rotor's blade, spun by squashing it toward its hub, reaches down to row 28; under it every
// frame must show the first one's body, or swapping them makes the body boil
function bodyChanges(name) {
  const art = readPngAlpha(join(LAKE_ART, LAKE_SPRITES[name].file));
  const { frameWidth, frameHeight } = LAKE_SPRITES[name];
  const shown = (x, y) => art.colorKey(x, y) * (art.alpha(x, y) > 0);
  const changes = [];
  for (let frame = 1; frame < 3; frame++) {
    for (let y = 29; y < frameHeight; y++) {
      const row = Array.from({ length: frameWidth }, (_, x) => x);
      row
        .filter((x) => shown(frame * frameWidth + x, y) !== shown(x, y))
        .forEach((x) => changes.push(`frame ${frame} at ${x},${y}`));
    }
  }

  return changes;
}

describe('the lake raid, as first built', () => {
  it('splashes a bomb into the lake at the surface, not down at its bed out of sight', () => {
    const { game, deck } = createChaseGame();
    dropBomb(game, { x: deck.x - 14, y: 176 });

    for (let i = 0; i < 40 && game.lakeRaid.bombs.length; i++) {
      updateBombs(game);
    }

    expect(game.lakeRaid.rings[0].y).toBe(LAKE.level);
  });

  it('ends the blast in smoke drifting off, never a dark round puff that reads as a bomb', () => {
    const { file, frames, frameWidth, frameHeight } = LAKE_SPRITES.blast;
    const art = readPngAlpha(join(LAKE_ART, file));
    const left = (frames - 1) * frameWidth;
    const columns = new Set();
    const rows = new Set();
    for (let y = 0; y < frameHeight; y++) {
      for (let x = left; x < left + frameWidth; x++) {
        if (art.alpha(x, y) > 0) {
          columns.add(x);
          rows.add(y);
        }
      }
    }

    expect(columns.size).toBeGreaterThan(rows.size * 1.5);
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

  // the three rotor frames were three slightly different machines, and the body boiled
  it('keeps one gyrocopter body under all three rotor frames, whole and scorched', () => {
    expect(bodyChanges('gyro')).toEqual([]);
    expect(bodyChanges('gyroHit')).toEqual([]);
  });

  // the first aim led the gyrocopter by a pixel a tick, slower than it flies, and the bomb only
  // clipped its trailing edge
  it('sends a bomb hit back into the middle of the gyrocopter, where it will be by then', () => {
    for (const ahead of [0, 30]) {
      const { game } = createChaseGame();
      launchGyro(game);
      const gyro = Object.assign(game.lakeRaid.gyro, { x: game.player.x + ahead, bombs: 0 });
      dropBomb(game, { x: game.player.x, y: 170 });
      const [bomb] = game.lakeRaid.bombs;
      batBomb(game, bomb, 1);

      let gap = Infinity;
      while (game.lakeRaid.bombs.length && gyro.state === 'flying') {
        updateGyro(game);
        gap = bomb.x + bomb.vx - gyro.x;
        updateBombs(game);
      }

      expect(gyro.state, `${ahead} ahead`).toBe('downed');
      expect(Math.abs(gap), `${ahead} ahead`).toBeLessThan(8);
    }
  });

  // the painting faces left, and the gyrocopter flew tail first
  it('faces the gyrocopter the way it flies: its pale tail fin behind the anchor', () => {
    const art = readPngAlpha(join(LAKE_ART, LAKE_SPRITES.gyro.file));
    const { frameWidth, frameHeight, anchorX } = LAKE_SPRITES.gyro;
    const fin = [];
    for (let x = 0; x < frameWidth; x++) {
      for (let y = 22; y < frameHeight; y++) {
        const [red, green, blue] = art.rgb(x, y);
        if (art.alpha(x, y) > 0 && (red + green + blue) / 3 > 150) {
          fin.push(x);
        }
      }
    }

    expect(fin.reduce((sum, x) => sum + x, 0) / fin.length).toBeLessThan(anchorX - 10);
  });
});
