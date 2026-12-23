import { basename, join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { ENEMY_SPRITES } from '../../../src/data/enemies/enemy-sprites.js';
import { enemySheetReady, loadEnemySprites } from '../../../src/render/fighters/enemy-sheets.js';
import { paintedPixels, readPngAlpha } from '../../support/png-alpha.js';
import { TrackedImage } from '../../support/tracked-image.js';

// Bug: the enemy sheets took 251 MB once the browser had unpacked them to draw, 42 MB for the Naga
// Raja alone. A boss's sheet is a grid of cells each as
// big as the boss's widest move, so 88 to 96 percent of it was empty, and the empty pixels cost as
// much memory as painted ones: too much for a phone.
const GAME_ROOT = join(import.meta.dirname, '../../../');
const MEGABYTE = 1024 * 1024;
// every road's sheets together, which no run holds at once (enemy-sheets-per-mission.test.js keeps that
// at 24): the last raise was for the Ap and her three raiders, coming in after Sambor Prei Kuk's lions
const MOST_MEGABYTES = 80;
const LEAST_PAINTED = 0.25;
// the Pole Vaulter's pole is longer than he is tall and nearly always aslant, so even the tightest box
// round him is mostly air; his whole sheet unpacks to about a megabyte
const LEAST_OF = { 'vaulter.png': 0.2 };

// every sheet the game can load, whichever road asks for it
function loadedSheets() {
  const sheets = loadEnemySprites({
    createImage: () => new TrackedImage(),
    createCanvas: () => null,
    baseUrl: '',
  });
  Object.keys(ENEMY_SPRITES).forEach((id) => enemySheetReady(sheets, id));

  return Object.values(sheets.images);
}

function paintedShare(path) {
  const image = readPngAlpha(join(GAME_ROOT, path));

  return paintedPixels(image) / (image.width * image.height);
}

describe('the enemy sheets the game loads', () => {
  it('take a few dozen megabytes unpacked, not hundreds', () => {
    const bytes = loadedSheets().reduce((sum, image) => sum + image.width * image.height * 4, 0);
    expect(bytes / MEGABYTE).toBeLessThan(MOST_MEGABYTES);
  });

  it('are mostly painted, with the empty space round each frame cut away', () => {
    for (const image of loadedSheets()) {
      const least = LEAST_OF[basename(image.path)] ?? LEAST_PAINTED;
      expect(paintedShare(image.path), image.path).toBeGreaterThan(least);
    }
  });
});
