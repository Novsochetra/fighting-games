import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { flock, haze } from '../../../src/data/backdrops/neak-pean-air-life.js';
import { CAUSEWAY_PERCH } from '../../../src/data/backdrops/neak-pean-life-lake.js';
import { NEAK_PEAN_LIFE, withLife } from '../../../src/data/backdrops/neak-pean-life.js';
import { NEAK_PEAN } from '../../../src/data/backdrops/neak-pean.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const ASSETS = fileURLToPath(new URL('../../../assets/backdrops/neak-pean/', import.meta.url));
const scenes = Object.entries(NEAK_PEAN.scenes);
const layersOf = ({ layers, fronts }) => [...layers, ...fronts];

function effectsOf({ ambient, afterBoss = [], ...scene }) {
  const behind = layersOf(scene).flatMap(({ airBehind = [] }) => airBehind);

  return [...ambient, ...afterBoss, ...behind];
}

const moversOf = (scene) => effectsOf(scene).flatMap(({ movers = [] }) => movers);

function paintedShare(image, [left, top, width, height]) {
  let painted = 0;
  for (let y = top; y < top + height; y++) {
    for (let x = left; x < left + width; x++) {
      painted += image.alpha(x, y) > 0 ? 1 : 0;
    }
  }

  return painted / (width * height);
}

describe('the shared life of Neak Pean', () => {
  it("names only layers its zone's scene has", () => {
    for (const [zone, { layers = {} }] of Object.entries(NEAK_PEAN_LIFE)) {
      const names = layersOf(NEAK_PEAN.scenes[zone]).map(({ name }) => name);

      expect(names, zone).toEqual(expect.arrayContaining(Object.keys(layers)));
    }
  });

  it('stirs only what is painted, within its picture', () => {
    const stirring = scenes.flatMap(([, scene]) => layersOf(scene)).filter(({ stir }) => stir);
    expect(stirring.length).toBeGreaterThan(0);

    for (const { name, stir } of stirring) {
      const image = readPngAlpha(join(ASSETS, `${name}.png`));
      for (const box of stir) {
        const [left, top, width, height] = box;

        expect(left + width, name).toBeLessThanOrEqual(image.width);
        expect(top + height, name).toBeLessThanOrEqual(image.height);
        expect(paintedShare(image, box), `${name} ${box}`).toBeGreaterThan(0.3);
      }
    }
  });

  it('loads every picture a mover shows, its poses too', () => {
    const shown = scenes
      .flatMap(([, scene]) => moversOf(scene))
      .flatMap(({ frames, poses = {} }) => [...frames, ...Object.values(poses).flat()]);
    const missing = shown.filter((name) => name !== 'air-off' && !NEAK_PEAN.fx.includes(name));

    expect([...new Set(missing)]).toEqual([]);
  });

  it('never flies two sizes of flock over one scene', () => {
    for (const [zone, scene] of scenes) {
      const birds = moversOf(scene).filter(({ path }) => path.kind === 'flight');
      const sizes = new Set(birds.map(({ frames }) => frames[0]));

      expect(sizes.size, zone).toBeLessThanOrEqual(1);
    }
  });
});

describe('the egret that comes down behind the causeway', () => {
  // a plane behind the road moves on six tenths of it, from 534 px before the zone's left wall
  const COLUMN_OF_ZONE = 320;

  it('lands on the highest stone of the painted gallery, with the open lake over it', () => {
    const [x, foot] = CAUSEWAY_PERCH;
    const gallery = readPngAlpha(join(ASSETS, 'cw-near.png'));
    const column = x + COLUMN_OF_ZONE;

    expect(gallery.alpha(column, foot + 1)).toBeGreaterThan(0);
    expect(gallery.alpha(column, foot - 3)).toBe(0);
  });
});

describe('a scene with its life', () => {
  const [far] = flock([400, 20], [-30, 90], { count: 1 });
  const scene = {
    layers: [{ name: 'wood' }, { name: 'near' }],
    fronts: [],
    ambient: [{ kind: 'npLife', plane: 'road', movers: [far, ...haze(90), { frames: ['fish'] }] }],
  };

  it('sends far flocks and haze behind its layers, whatever plane they were asked on', () => {
    const { ambient, layers } = withLife('nowhere', scene);
    const [{ movers }] = layers[0].airBehind;

    expect(ambient[0].movers).toEqual([{ frames: ['fish'] }]);
    expect(movers).toHaveLength(1 + haze(90).length);
    expect(layers[1]).toEqual({ name: 'near' });
  });

  it('keeps a flock clear of the status bars', () => {
    for (const [, y] of far.path.line) {
      expect(y).toBeGreaterThanOrEqual(52);
    }
  });
});
