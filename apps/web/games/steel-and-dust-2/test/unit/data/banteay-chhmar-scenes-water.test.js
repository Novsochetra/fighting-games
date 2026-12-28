import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { BARAY_SCENE } from '../../../src/data/backdrops/banteay-chhmar-scene-baray.js';
import { CAUSEWAY_SCENE } from '../../../src/data/backdrops/banteay-chhmar-scene-causeway.js';
import { MOAT_SCENE } from '../../../src/data/backdrops/banteay-chhmar-scene-moat.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = fileURLToPath(new URL('../../../assets/backdrops/banteay-chhmar/', import.meta.url));
const VIEW = 384;
const mission = MISSIONS.find(({ theme }) => theme === 'banteayChhmar');
const [baray, causeway, moat, gallery] = mission.zones;
const SCENES = [BARAY_SCENE, CAUSEWAY_SCENE, MOAT_SCENE];
// the gallery's carved wall begins this far before its zone, at the road's own pace
const WALL = gallery.left - 320;
const SHORE = baray.left + BARAY_SCENE.cutAt;

const picturesOf = ({ layers, fronts }) => [...layers, ...fronts];
const sizeOf = ({ name }) => pngSize(join(FOLDER, `${name}.png`));
const layerOf = (scene, name) => picturesOf(scene).find((layer) => layer.name === name);
const leftOf = (layer, zone, camera) => (zone.left - camera) * layer.parallax + layer.shiftX;

// how far the picture reaches past what is seen of it, at its worst, while the camera goes from one
// place to another and something as fast as the road covers all from `end` on
function spare(layer, { zone, from, to, end }) {
  const cameras = Array.from({ length: Math.floor((to - from) / 8) + 1 }, (_, i) => from + i * 8);

  return Math.min(
    ...cameras.map((camera) => {
      const right = leftOf(layer, zone, camera) + sizeOf(layer).width;

      return right - Math.min(VIEW, end - camera);
    }),
  );
}

describe('the scenery of the dry lake, the causeway and the moat', () => {
  it('has every picture on disk, as tall as the view', () => {
    for (const scene of SCENES) {
      for (const picture of [scene.plate, ...picturesOf(scene)]) {
        expect(sizeOf(picture).height, picture.name).toBe(216);
      }
    }
  });

  it('has a sky wide enough for its slow drift across a zone', () => {
    for (const { plate } of SCENES) {
      const crossed = (causeway.left - baray.left) * plate.parallax;

      expect(sizeOf(plate).width + plate.shiftX, plate.name).toBeGreaterThanOrEqual(VIEW + crossed);
    }
  });

  it('never shows where a plane of the dry lake ends', () => {
    const walk = { zone: baray, from: 0, to: SHORE, end: SHORE };

    for (const layer of picturesOf(BARAY_SCENE).filter(({ uncut }) => !uncut)) {
      expect(leftOf(layer, baray, 0), layer.name).toBeCloseTo(0);
      expect(spare(layer, walk), layer.name).toBeGreaterThanOrEqual(0);
    }
  });

  it('never shows where a plane of the temple ends, before the carved wall hides it', () => {
    const walk = { zone: causeway, from: SHORE - VIEW, to: WALL, end: WALL };

    for (const name of ['lake-far', 'lake-wall', 'lake-front-wall']) {
      expect(spare(layerOf(CAUSEWAY_SCENE, name), walk), name).toBeGreaterThanOrEqual(0);
    }
  });

  it('hides the end of the dry lake behind the middle of the great fig', () => {
    const fig = layerOf(BARAY_SCENE, 'lake-shore');

    expect(fig).toMatchObject({ parallax: 1, uncut: true });
    expect(leftOf(fig, baray, 0) + sizeOf(fig).width / 2).toBe(SHORE);
  });

  it('goes on with the near plane of the lake where the causeway leaves it', () => {
    const before = layerOf(CAUSEWAY_SCENE, 'causeway-near');
    const after = layerOf(MOAT_SCENE, 'moat-near');
    const gap = (camera) => leftOf(after, moat, camera) - leftOf(before, causeway, camera);

    expect(gap(causeway.left)).toBeCloseTo(gap(moat.right));
    expect(gap(causeway.left)).toBeGreaterThan(sizeOf(before).width - 40);
  });

  it('runs the planes faster the nearer they are, the fronts faster than the road', () => {
    for (const scene of SCENES) {
      const speeds = picturesOf(scene).map(({ parallax }) => parallax);

      expect(speeds).toEqual([...speeds].sort((slower, faster) => slower - faster));
      expect(scene.layers.every(({ parallax }) => parallax <= 1)).toBe(true);
      expect(scene.fronts.every(({ parallax }) => parallax > 1)).toBe(true);
    }
  });
});
