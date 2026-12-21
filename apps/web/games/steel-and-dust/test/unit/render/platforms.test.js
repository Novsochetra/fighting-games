import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GROUND_Y } from '../../../src/config.js';
import { PLATFORM_SPRITES } from '../../../src/data/platform-sprites.js';
import { createPainter } from '../../../src/render/painter.js';
import { drawPlatforms, loadPlatformSprites } from '../../../src/render/scene/platforms.js';
import { FakeImage } from '../../support/fake-image.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { createRecordingContext } from '../../support/recording-canvas.js';

const sheets = loadPlatformSprites({ createImage: () => new FakeImage(), baseUrl: '' });
const DIRECTORY = new URL('../../../assets/sprites/platforms/', import.meta.url);

// the stretches of one row of a sprite that are not see-through, as [first, last] columns
function opaqueRuns(png, y, from, to) {
  const runs = [];
  for (let x = from; x < to; x++) {
    if (png.alpha(x, y) && (x === from || !png.alpha(x - 1, y))) {
      runs.push([x, x]);
    }

    if (png.alpha(x, y)) {
      runs.at(-1)[1] = x;
    }
  }

  return runs;
}

function terrainWith(platforms, heightAt = () => GROUND_Y) {
  const heights = Int16Array.from({ length: 2000 }, (_, x) => heightAt(x));

  return { heights, platforms };
}

function draws(terrain, cameraX = 0, loaded = sheets) {
  const { context, log } = createRecordingContext(null);
  drawPlatforms(createPainter(context), { cameraX, terrain, sheets: loaded });

  return log
    .filter((call) => call.startsWith('drawImage('))
    .map((call) => call.slice(10, -1).split(','));
}

describe('platforms', () => {
  it('load one sprite per kind, as wide as the platform it makes', () => {
    for (const [kind, sprite] of Object.entries(PLATFORM_SPRITES)) {
      expect(sheets.ready[kind], kind).toBe(true);
      expect(sheets.images[kind].width / 2, kind).toBe(sprite.width);
    }
  });

  it('end in a clean cross-section of one leg in each half, under the leg it names', () => {
    for (const [kind, sprite] of Object.entries(PLATFORM_SPRITES)) {
      const png = readPngAlpha(fileURLToPath(new URL(sprite.file, DIRECTORY)));
      const half = png.width / 2;
      sprite.legs.forEach((legX, side) => {
        const runs = opaqueRuns(png, png.height - 1, side * half, (side + 1) * half);
        expect(runs, `${kind} leg ${side}`).toHaveLength(1);
        expect(legX * 2, `${kind} leg ${side}`).toBeGreaterThanOrEqual(runs[0][0]);
        expect(legX * 2, `${kind} leg ${side}`).toBeLessThanOrEqual(runs[0][1]);
      });
    }
  });

  it('stand fighters on a row that runs nearly the whole width of the deck', () => {
    for (const [kind, sprite] of Object.entries(PLATFORM_SPRITES)) {
      const png = readPngAlpha(fileURLToPath(new URL(sprite.file, DIRECTORY)));
      const covered = opaqueRuns(png, sprite.topY, 0, png.width).reduce(
        (sum, [first, last]) => sum + last - first + 1,
        0,
      );
      expect(covered / png.width, kind).toBeGreaterThanOrEqual(0.9);
    }
  });

  it('grow a deck its legs down to the ground under each leg, slope or not', () => {
    const slope = (x) => (x < 400 ? GROUND_Y : GROUND_Y - 10);
    const terrain = terrainWith([{ x: 350, y: 120, width: 80, kind: 'planks' }], slope);
    const [left, right, deck] = draws(terrain);
    const { height } = sheets.images.planks;
    const { topY } = PLATFORM_SPRITES.planks;
    const legTop = 120 + (height - topY) / 2;
    expect(left).toEqual([
      'img(planks.png)',
      '0',
      String(height - 1),
      '80',
      '1',
      '350',
      String(legTop),
      '40',
      String(GROUND_Y - legTop),
    ]);
    expect(right).toEqual([
      'img(planks.png)',
      '80',
      String(height - 1),
      '80',
      '1',
      '390',
      String(legTop),
      '40',
      String(GROUND_Y - 10 - legTop),
    ]);
    expect(deck).toEqual([
      'img(planks.png)',
      '350',
      String(Math.round(120 - topY / 2)),
      '80',
      String(height / 2),
    ]);
  });

  it('stop a leg at the ground where the road rises under it, and leave the other whole', () => {
    const step = (x) => (x < 390 ? GROUND_Y : GROUND_Y - 20);
    const y = GROUND_Y - 30;
    const terrain = terrainWith([{ x: 350, y, width: 80, kind: 'mossledge' }], step);
    const { height } = sheets.images.mossledge;
    const { topY } = PLATFORM_SPRITES.mossledge;
    const top = Math.round(y - topY / 2);
    const halves = draws(terrain).filter(([, , row]) => row === '0');
    const reach = (rise) => (rise + topY / 2) * 2;

    expect(height).toBeGreaterThan(reach(30));
    expect(halves).toEqual([
      ['img(mossledge.png)', '0', '0', '80', reach(30), '350', top, '40', reach(30) / 2].map(
        String,
      ),
      ['img(mossledge.png)', '80', '0', '80', reach(10), '390', top, '40', reach(10) / 2].map(
        String,
      ),
    ]);
  });

  it('set a temple lintel on its own top row and pillars', () => {
    const { topY } = PLATFORM_SPRITES.lintel;
    const terrain = terrainWith([{ x: 350, y: 130, width: 80, kind: 'lintel' }]);
    const [left, right, lintel] = draws(terrain);
    const legTop = 130 + (40 - topY) / 2;
    expect(left).toEqual([
      'img(lintel.png)',
      '0',
      '39',
      '80',
      '1',
      '350',
      String(legTop),
      '40',
      String(GROUND_Y - legTop),
    ]);
    expect(right.slice(1, 7)).toEqual(['80', '39', '80', '1', '390', String(legTop)]);
    expect(lintel).toEqual([
      'img(lintel.png)',
      '350',
      String(Math.round(130 - topY / 2)),
      '80',
      '20',
    ]);
  });

  it('skip platforms off screen and sprites not loaded yet', () => {
    const terrain = terrainWith([{ x: 900, y: 140, width: 80, kind: 'planks' }]);
    expect(draws(terrain, 0)).toEqual([]);
    expect(draws(terrain, 600, { images: sheets.images, ready: {} })).toEqual([]);
    expect(draws(terrain, 600)).toHaveLength(3);
  });
});
