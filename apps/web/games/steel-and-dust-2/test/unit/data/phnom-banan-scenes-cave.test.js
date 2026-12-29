import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_BANAN as THEME } from '../../../src/art/painted-themes/phnom-banan.js';
import { DEEP_SCENE } from '../../../src/data/backdrops/phnom-banan-scene-deep.js';
import { SHRINE_SCENE } from '../../../src/data/backdrops/phnom-banan-scene-shrine.js';
import { TOWERS_SCENE } from '../../../src/data/backdrops/phnom-banan-scene-towers.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const VIEW = 384;
const SCENES = {
  shrine: { scene: SHRINE_SCENE, wide: 1152 },
  deep: { scene: DEEP_SCENE, wide: 1152 },
  towers: { scene: TOWERS_SCENE, wide: VIEW },
};
// the cliff's own layers, which the cave's scene carries on, are tested with the cliff
const OURS = /^(shrine|deep|towers)-/;
const sizeOf = (name) => pngSize(join(FOLDER, `${name}.png`));
const layersOf = ({ layers, fronts }) =>
  [...layers, ...fronts].filter(({ name }) => OURS.test(name));
const everyLayer = Object.values(SCENES).flatMap(({ scene }) => layersOf(scene));

describe('the scenery of the shrine cave, the deep and the five towers', () => {
  it('finds every layer on disk, as tall as the view', () => {
    const plates = [DEEP_SCENE.plate, TOWERS_SCENE.plate];
    for (const { name } of [...plates, ...everyLayer]) {
      expect(sizeOf(name).height, name).toBe(216);
    }
  });

  it('keeps what is far off wide enough for the whole walk of its zone', () => {
    const far = Object.values(SCENES).flatMap(({ scene, wide }) =>
      [scene.plate, ...layersOf(scene)]
        .filter(({ name, parallax }) => OURS.test(name) && parallax < 0.75)
        .map((layer) => ({ ...layer, wide })),
    );

    for (const { name, parallax, shiftX = 0, wide } of far) {
      const seen = VIEW + parallax * (wide - VIEW);
      expect(sizeOf(name).width + shiftX, name).toBeGreaterThanOrEqual(Math.floor(seen));
    }
  });

  it('plays each flow in whole frames, inside its layer', () => {
    for (const { name, flow } of everyLayer.filter((layer) => layer.flow)) {
      const { width, height } = sizeOf(flow.name);
      expect(width % flow.frames, name).toBe(0);
      expect(flow.y + height, name).toBeLessThanOrEqual(216);
      expect(flow.x + width / flow.frames, name).toBeLessThanOrEqual(sizeOf(name).width);
    }
  });

  it('keeps the cave behind its mouth and out of the Deep, and the valley outside', () => {
    for (const { name, within } of layersOf(SHRINE_SCENE)) {
      expect(within, name).toEqual([-20, 1302]);
    }

    const valley = SHRINE_SCENE.layers.filter(
      ({ name, parallax }) => !OURS.test(name) && parallax < 1,
    );
    for (const { name, within } of valley) {
      expect(within, name).toEqual([-Infinity, -20]);
    }
  });

  it('keeps the Deep between its two rides', () => {
    expect(DEEP_SCENE).toMatchObject({ cutOwnStart: true, cutAt: 1302 });
  });

  it('fades in what a ride reaches, so it never stands over the zone before it', () => {
    for (const { name, fade } of [...layersOf(DEEP_SCENE), ...layersOf(TOWERS_SCENE)]) {
      expect(fade, name).toBe(true);
    }
  });

  it('lays what is far behind the road and what is near before it', () => {
    for (const [zone, { scene }] of Object.entries(SCENES)) {
      expect(Math.max(...scene.layers.map(({ parallax }) => parallax)), zone).toBeLessThanOrEqual(
        1,
      );
      expect(Math.min(...scene.fronts.map(({ parallax }) => parallax)), zone).toBeGreaterThan(1);
    }
  });

  it('washes each zone only in colors its theme grades with', () => {
    for (const [zone, { scene }] of Object.entries(SCENES)) {
      for (const [color] of Object.values(scene.grade)) {
        expect(THEME.grade, `${zone} ${color}`).toHaveProperty(color);
      }
    }
  });
});
