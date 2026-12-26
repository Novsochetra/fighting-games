import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { FLOOD_LOOKS } from '../../../src/art/flood-colors.js';
import { PHNOM_DA_FX } from '../../../src/data/backdrops/phnom-da-fx.js';
import { PHNOM_DA } from '../../../src/data/backdrops/phnom-da.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { SHEET } from '../../../src/render/scene/flood/water-sheet.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/phnom-da/fx');
const sizeOf = (name) => pngSize(join(FOLDER, `${name}.png`));
const LOOPS = new Set(
  PHNOM_DA_FX.filter((name) => /-\d$/.test(name)).map((name) => name.slice(0, -2)),
);

describe("Phnom Da's light and water", () => {
  it('names every picture once, each one on disk', () => {
    expect(new Set(PHNOM_DA_FX).size).toBe(PHNOM_DA_FX.length);
    PHNOM_DA_FX.forEach((name) => expect(sizeOf(name).width, name).toBeGreaterThan(0));
  });

  it('plays every loop in frames of one size, so none jumps on its spot', () => {
    for (const loop of LOOPS) {
      const frames = PHNOM_DA_FX.filter((name) => /-\d$/.test(name) && name.slice(0, -2) === loop);
      const sizes = new Set(frames.map((name) => Object.values(sizeOf(name)).join('x')));

      expect([...sizes], loop).toHaveLength(1);
    }
  });

  it('has a sheet of water for the scene of every zone, each cut as the flood reads it', () => {
    const scenes = MISSIONS.find(({ theme }) => theme === 'phnomDa').zones.map(
      ({ scene }) => scene,
    );
    expect(PHNOM_DA.floodLooks).toEqual(expect.arrayContaining(scenes));

    for (const look of PHNOM_DA.floodLooks) {
      expect(sizeOf(`water-${look}`), look).toMatchObject(SHEET);
      expect(FLOOD_LOOKS[look], look).toBeDefined();
    }
  });

  it('draws no bird out of boxes: each is cut from a painting, and loaded', () => {
    const flocks = Object.values(PHNOM_DA.scenes)
      .flatMap(({ ambient, phaseTwo = [], afterBoss = [] }) => [
        ...ambient,
        ...phaseTwo,
        ...afterBoss,
      ])
      .filter(({ kind }) => kind === 'birds');

    expect(flocks.length).toBeGreaterThan(3);
    flocks.forEach(({ frames }) => expect(PHNOM_DA_FX).toEqual(expect.arrayContaining(frames)));
  });

  it('flashes in the sky of every zone with thunder, as often as it rolls', () => {
    const stormy = MISSIONS.flatMap(({ zones }) => zones).filter(
      ({ ambience }) => ambience?.thunder,
    );
    expect(stormy.map(({ scene }) => scene)).toEqual(['village', 'cut']);

    for (const { scene, ambience } of stormy) {
      const { ambient } = PHNOM_DA.scenes[scene];
      const flash = ambient.find(({ kind, every = 1 }) => kind === 'cloudFlash' && every === 1);
      expect(flash?.period, scene).toBe(ambience.thunder);
    }
  });
});
