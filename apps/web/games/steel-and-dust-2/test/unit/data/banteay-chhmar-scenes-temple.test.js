import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { GALLERY_SCENE } from '../../../src/data/backdrops/banteay-chhmar-scene-gallery.js';
import { HEART_SCENE } from '../../../src/data/backdrops/banteay-chhmar-scene-heart.js';
import { SANCTUARY_SCENE } from '../../../src/data/backdrops/banteay-chhmar-scene-sanctuary.js';
import { YARD_SCENE } from '../../../src/data/backdrops/banteay-chhmar-scene-yard.js';
import { BANTEAY_CHHMAR as SPEC } from '../../../src/data/missions/specs/27-banteay-chhmar.js';
import { readPngAlpha } from '../../support/png-alpha.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = fileURLToPath(new URL('../../../assets/backdrops/banteay-chhmar/', import.meta.url));
const VIEW = { width: 384, height: 216 };
const ROAD = 300;
const HALF_ROAD = ROAD / 2;
// `from` and `to`: the camera's way over a zone, on foot half a road further than its walls
const ZONES = {
  gallery: { scene: GALLERY_SCENE, from: -HALF_ROAD, to: 1536 - VIEW.width },
  yard: { scene: YARD_SCENE, from: 0, to: 1152 - VIEW.width },
  heart: { scene: HEART_SCENE, from: 0, to: 1152 - VIEW.width + ROAD },
  sanctuary: { scene: SANCTUARY_SCENE, from: -HALF_ROAD, to: 0 },
};
const SUN = { left: 104, right: 132, top: 54, bottom: 82 };

const pathOf = (name) => join(FOLDER, `${name}.png`);
const piecesOf = ({ plate, layers, fronts }) => [plate, ...layers, ...fronts];
const columnAt = ({ shiftX = 0, parallax }, camera, x) =>
  Math.round(x - shiftX + camera * parallax);

function coversSun(layer) {
  const picture = readPngAlpha(pathOf(layer.name));
  for (let y = SUN.top; y <= SUN.bottom; y++) {
    for (let x = SUN.left; x <= SUN.right; x++) {
      const column = columnAt(layer, 0, x);
      if (column >= 0 && column < picture.width && picture.alpha(column, y) > 60) {
        return true;
      }
    }
  }

  return false;
}

describe('the scenery inside the temple of Banteay Chhmar', () => {
  it('has every picture on disk, as tall as the view', () => {
    for (const [zone, { scene }] of Object.entries(ZONES)) {
      for (const { name } of piecesOf(scene)) {
        expect(pngSize(pathOf(name)).height, `${zone} ${name}`).toBe(VIEW.height);
      }
    }
  });

  it('is wide enough that no plane ends on the screen', () => {
    for (const [zone, { scene, from, to }] of Object.entries(ZONES)) {
      const long = scene.layers.filter(({ parallax, drift }) => parallax < 1 && !drift);
      for (const layer of [scene.plate, ...long]) {
        const { width } = pngSize(pathOf(layer.name));
        expect(columnAt(layer, from, 0), `${zone} ${layer.name}`).toBeGreaterThanOrEqual(0);
        expect(columnAt(layer, to, VIEW.width), `${zone} ${layer.name}`).toBeLessThanOrEqual(width);
      }
    }
  });

  it('keeps the sky open where the sun stands as a zone begins', () => {
    for (const [zone, { scene }] of Object.entries(ZONES)) {
      const before = scene.layers.filter(({ drift }) => !drift).filter(coversSun);

      expect(
        before.map(({ name }) => name),
        zone,
      ).toEqual([]);
    }
  });

  it('lays what is far behind the road and what is near before it', () => {
    for (const [zone, { scene }] of Object.entries(ZONES)) {
      expect(Math.max(...scene.layers.map(({ parallax }) => parallax)), zone).toBeLessThanOrEqual(
        1,
      );
      expect(Math.min(...scene.fronts.map(({ parallax }) => parallax)), zone).toBeGreaterThan(1);
    }
  });

  it('is laid over the zones it was measured for', () => {
    const widths = SPEC.zones
      .filter(({ scene }) => ZONES[scene])
      .map(({ scene, screens = 1 }) => [scene, screens * VIEW.width]);

    expect(Object.fromEntries(widths)).toEqual({
      gallery: 1536,
      yard: 1152,
      heart: 1152,
      sanctuary: 384,
    });
  });
});
