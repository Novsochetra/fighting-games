import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { BRIDGE_AIR } from '../../../src/data/backdrops/phnom-banan-air-bridge.js';
import { behindLayers } from '../../../src/data/backdrops/phnom-banan-air-behind.js';
import { DEEP_AIR } from '../../../src/data/backdrops/phnom-banan-air-deep.js';
import { RIVER_AIR } from '../../../src/data/backdrops/phnom-banan-air-river.js';
import { SHRINE_AIR } from '../../../src/data/backdrops/phnom-banan-air-shrine.js';
import { STAIR_AIR } from '../../../src/data/backdrops/phnom-banan-air-stair.js';
import { TOWERS_AIR } from '../../../src/data/backdrops/phnom-banan-air-towers.js';
import { drip } from '../../../src/data/backdrops/phnom-banan-air-water.js';
import { PHNOM_BANAN as BACKDROP } from '../../../src/data/backdrops/phnom-banan.js';

const AIRS = {
  river: RIVER_AIR,
  bridge: BRIDGE_AIR,
  stair: STAIR_AIR,
  shrine: SHRINE_AIR,
  deep: DEEP_AIR,
  towers: TOWERS_AIR,
};
const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const fileOf = (name) => `${folder}${name.includes('/') ? '' : 'fx/'}${name}.png`;

const effectsOf = ({ ambient, behind }) => [...ambient, ...Object.values(behind).flat()];

const piecesOf = (air) =>
  effectsOf(air).flatMap(({ loops = [], movers = [], lights = [] }) => [
    ...loops,
    ...movers,
    ...lights,
  ]);

describe("Phnom Banan's air", () => {
  it('has every picture it plays on disk, and names each to be loaded', () => {
    for (const [scene, air] of Object.entries(AIRS)) {
      expect(
        air.fx.filter((name) => !existsSync(fileOf(name))),
        scene,
      ).toEqual([]);
      expect(
        air.fx.filter((name) => !BACKDROP.fx.includes(name)),
        scene,
      ).toEqual([]);
    }
  });

  it('plays only pictures it has named', () => {
    for (const [scene, air] of Object.entries(AIRS)) {
      const played = piecesOf(air).flatMap(({ frames = [], name, fall }) => [
        ...frames,
        ...(fall ? [...fall.lip.frames, ...fall.foam.frames] : []),
        ...(name ? [name] : []),
      ]);

      expect(
        played.filter((picture) => !air.fx.includes(picture)),
        scene,
      ).toEqual([]);
    }
  });

  it('moves in every place, and keeps the tell of its ambush', () => {
    for (const [scene, air] of Object.entries(AIRS)) {
      expect(piecesOf(air).length, scene).toBeGreaterThan(10);
      expect(air.ambient.at(-1), scene).toEqual({ kind: 'hideTell', plane: 'front' });
    }
  });

  it('moves behind layers its scene has, and only with what can be drawn there', () => {
    for (const [scene, { behind }] of Object.entries(AIRS)) {
      const layers = BACKDROP.scenes[scene].layers.map(({ name }) => name);

      for (const [layer, effects] of Object.entries(behind)) {
        expect(layers, scene).toContain(layer);
        for (const { kind } of effects) {
          expect(['loops', 'npLife', 'batRibbon', 'gongRibbon'], `${scene} ${layer}`).toContain(
            kind,
          );
        }
      }
    }
  });

  it('never has two of its movers on one path alike in step', () => {
    for (const [scene, air] of Object.entries(AIRS)) {
      const movers = effectsOf(air).flatMap(({ movers: own = [] }) => own);
      const steps = movers.map(({ frames, path }) => JSON.stringify([frames[0], path]));

      expect(new Set(steps).size, scene).toBe(steps.length);
    }
  });
});

describe('a drip', () => {
  const made = drip(40, [50, 150], { every: 240 });

  it('swells for as long as it is gone, then starts again', () => {
    expect(made.bead.frames.length * made.bead.period).toBe(240);
    expect(made.bead.frames.at(-1)).toBe('air-off');
  });

  it('falls from the rock to its floor and rings there', () => {
    const [drop, plip, ring] = made.movers;

    expect(drop.path.to).toEqual([40, 150]);
    expect(plip.path.y).toBe(149);
    expect(ring.path.y).toBe(150);
  });
});

describe('behindLayers', () => {
  it('hangs effects after what a layer has behind it, and leaves the others be', () => {
    const layers = [{ name: 'far', airBehind: ['haze'] }, { name: 'near' }];

    expect(behindLayers(layers, { far: ['birds'] })).toEqual([
      { name: 'far', airBehind: ['haze', 'birds'] },
      { name: 'near' },
    ]);
  });
});
