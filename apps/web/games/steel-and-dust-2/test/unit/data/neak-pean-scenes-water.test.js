import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { CAUSEWAY_SCENE } from '../../../src/data/backdrops/neak-pean-scene-causeway.js';
import { EDGE_SCENE } from '../../../src/data/backdrops/neak-pean-scene-edge.js';
import { GALLOP_SCENE } from '../../../src/data/backdrops/neak-pean-scene-gallop.js';
import { lakeLayers } from '../../../src/data/backdrops/neak-pean-scene-layers.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = fileURLToPath(new URL('../../../assets/backdrops/neak-pean/', import.meta.url));
const VIEW = 384;
const mission = MISSIONS.find(({ theme }) => theme === 'neakPean');

// each scene with its zone's place on the road and how far before the zone it first shows
const SCENES = [
  { scene: EDGE_SCENE, zone: mission.zones[0], lead: 300 },
  { scene: GALLOP_SCENE, zone: mission.zones[1], lead: 534 },
  { scene: CAUSEWAY_SCENE, zone: mission.zones[2], lead: 534 },
];

const picturesOf = ({ layers, fronts }) => [...layers, ...fronts];
// the island comes nearer, so it changes its pace on the way
const isStepOfIsland = (name) => /isle-\d$/.test(name);
const sizeOf = ({ name }) => pngSize(join(FOLDER, `${name}.png`));

describe('the scenery of the lake zones', () => {
  it('has every plate on disk, as tall as the view and wider than it', () => {
    for (const { scene } of SCENES) {
      const { width, height } = sizeOf(scene.plate);

      expect(height, scene.plate.name).toBe(216);
      expect(width, scene.plate.name).toBeGreaterThan(VIEW);
    }
  });

  it('draws each layer long enough for the camera to cross its zone', () => {
    for (const { scene, zone, lead } of SCENES) {
      const crossing = zone.right - VIEW - zone.left;

      for (const layer of picturesOf(scene)) {
        const { width, height } = sizeOf(layer);
        const travel = lead + Math.min(crossing, layer.fadeOut?.[1] ?? crossing);

        expect(height, layer.name).toBe(216);
        expect(width, layer.name).toBeGreaterThanOrEqual(VIEW + travel * layer.parallax);
      }
    }
  });

  it('runs the planes faster the nearer they are, the fronts faster than the road', () => {
    for (const { scene } of SCENES) {
      const planes = picturesOf(scene).filter(({ name }) => !isStepOfIsland(name));
      const speeds = planes.map(({ parallax }) => parallax);

      expect(speeds).toEqual([...speeds].sort((slower, faster) => slower - faster));
      expect(scene.layers.every(({ parallax }) => parallax < 1)).toBe(true);
      expect(scene.fronts.every(({ parallax }) => parallax > 1)).toBe(true);
    }
  });
});

describe("the causeway's first light", () => {
  it('lies on the plate to the pixel, wherever the camera stands', () => {
    const { plate, layers } = CAUSEWAY_SCENE;
    const [firstLight] = layers;
    const [, gallop, causeway] = mission.zones;
    // a plate counts from where the two scenes meet, a layer from its zone's left wall
    const meet = (gallop.right + causeway.left) / 2;

    expect(sizeOf(firstLight)).toEqual(sizeOf(plate));
    expect(firstLight.parallax).toBe(plate.parallax);
    expect(firstLight.shiftX).toBe(plate.shiftX + (meet - causeway.left) * plate.parallax);
  });
});

describe('the island in the lake', () => {
  it('keeps its tower where it is as it comes a step nearer', () => {
    const steps = CAUSEWAY_SCENE.layers.filter(({ name }) => isStepOfIsland(name));
    const placeAt = ({ shiftX, parallax }, camera) => shiftX - camera * parallax;

    for (const [i, step] of steps.slice(1).entries()) {
      const [camera] = step.fadeIn;

      expect(Math.abs(placeAt(step, camera) - placeAt(steps[i], camera)), step.name).toBeLessThan(
        2,
      );
    }
  });
});

describe('a long picture of the lake', () => {
  it('starts on the left of the screen when its scene first shows', () => {
    const { standing, front } = lakeLayers('edge', 300);

    expect(standing('mid', 0.25)).toMatchObject({ name: 'edge-mid', shiftX: -75, fade: true });
    expect(front(1.25)).toMatchObject({ name: 'edge-front', shiftX: -375, uncut: true });
  });
});
