import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PHNOM_BANAN as THEME } from '../../../src/art/painted-themes/phnom-banan.js';
import { BRIDGE_SCENE } from '../../../src/data/backdrops/phnom-banan-scene-bridge.js';
import {
  CLIFF_FRONTS,
  CLIFF_LAYERS,
  CLIFF_PLATE,
  STAIR_PLATE,
} from '../../../src/data/backdrops/phnom-banan-scene-cliff.js';
import {
  BRIDGE_PLATE,
  RIVER_PLATE,
  dayLayers,
} from '../../../src/data/backdrops/phnom-banan-scene-day.js';
import { RIVER_SCENE } from '../../../src/data/backdrops/phnom-banan-scene-river.js';
import { STAIR_SCENE } from '../../../src/data/backdrops/phnom-banan-scene-stair.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { plateLeft } from '../../../src/render/scene/plate-picture.js';
import { sceneSpan } from '../../../src/render/scene/zone-scenes.js';
import { pngSize } from '../../support/png-size.js';

const FOLDER = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const VIEW = 384;
const mission = MISSIONS.find(({ theme }) => theme === 'phnomBanan');
const [river, bridge, stair, shrine] = mission.zones;

const SCENES = [
  { scene: RIVER_SCENE, zone: river, lead: 300 },
  { scene: BRIDGE_SCENE, zone: bridge, lead: 534 },
  { scene: STAIR_SCENE, zone: stair, lead: 534 },
];

const picturesOf = ({ layers, fronts }) => [...layers, ...fronts];
const sizeOf = ({ name }) => pngSize(join(FOLDER, `${name}.png`));
const isHill = ({ name }) => name.startsWith('hill-');
const hills = BRIDGE_SCENE.layers.filter(isHill);

const shareAt = ([from, to], camera) => Math.min(1, Math.max(0, (camera - from) / (to - from)));
const shownAt = ({ fadeIn, fadeOut }, camera) =>
  shareAt(fadeIn, camera) * (fadeOut ? 1 - shareAt(fadeOut, camera) : 1);

const plateAt = (plate, index, cameraX) =>
  plateLeft(plate, { span: sceneSpan(mission, index), cameraX });

describe('the scenery of the day zones', () => {
  it('has every picture on disk, as tall as the view', () => {
    const pictures = SCENES.flatMap(({ scene }) => [scene.plate, ...picturesOf(scene)]);

    for (const picture of [...pictures, ...CLIFF_LAYERS, ...CLIFF_FRONTS]) {
      expect(sizeOf(picture).height, picture.name).toBe(216);
    }
  });

  it('draws each long picture as far as the camera goes while its scene shows', () => {
    for (const { scene, zone, lead } of SCENES) {
      const span = sceneSpan(mission, mission.zones.indexOf(zone));
      const travel = span.to - VIEW / 2 - (zone.left - lead);
      const long = picturesOf(scene).filter(({ shiftX, parallax }) => shiftX === -lead * parallax);

      for (const layer of long.filter((each) => !isHill(each))) {
        const reached = Math.floor(VIEW + travel * layer.parallax);

        expect(sizeOf(layer).width, layer.name).toBeGreaterThanOrEqual(reached);
      }
    }
  });

  it('fills the screen with the sky from the first step to the last', () => {
    const places = [
      { plate: RIVER_PLATE, index: 0, from: 0, to: bridge.left - VIEW / 2 },
      { plate: BRIDGE_PLATE, index: 1, from: bridge.left - VIEW, to: stair.left - VIEW / 2 },
      { plate: STAIR_PLATE, index: 2, from: 2478, to: shrine.left - VIEW / 2 },
      { plate: CLIFF_PLATE, index: 3, from: stair.right - VIEW, to: shrine.left - 20 },
    ];

    for (const { plate, index, from, to } of places) {
      expect(plateAt(plate, index, from), plate.name).toBeLessThanOrEqual(0);
      expect(plateAt(plate, index, to) + sizeOf(plate).width).toBeGreaterThanOrEqual(VIEW);
    }
  });

  it('washes each zone only in colors its theme grades with', () => {
    for (const { scene } of SCENES) {
      for (const [color] of Object.values(scene.grade)) {
        expect(THEME.grade).toHaveProperty(color);
      }
    }
  });
});

describe('two zones under one sky', () => {
  const sameSky = (plate, next, index, cameras) =>
    cameras.map((camera) => plateAt(plate, index, camera) - plateAt(next, index + 1, camera));

  it('hands the river sky to the bridge on the same columns', () => {
    const steps = sameSky(RIVER_PLATE, BRIDGE_PLATE, 0, [1218, 1300, 1410, 1500]);

    expect(steps.every((step) => Math.abs(step) <= 1)).toBe(true);
  });

  it('keeps the valley in its place where the cave takes over from the stair', () => {
    const steps = sameSky(STAIR_PLATE, CLIFF_PLATE, 2, [3973, 4122, 4200, 4314]);

    expect(steps.every((step) => Math.abs(step) <= 1)).toBe(true);
  });
});

describe('the hill of the five towers', () => {
  it('comes nearer in steps, one of them whole wherever the bridge is walked', () => {
    for (let camera = hills[0].fadeIn[1]; camera < bridge.right - bridge.left; camera += 1) {
      const shares = hills.map((hill) => shownAt(hill, camera));

      expect(Math.max(...shares), `at ${camera}`).toBe(1);
      expect(shares.filter((share) => share > 0).length).toBeLessThanOrEqual(2);
    }
  });

  it('is one hill from the river to the bridge', () => {
    const fromRiver = RIVER_SCENE.layers.find(isHill);
    const [first] = hills;

    expect(first.name).toBe(fromRiver.name);
    expect(first.shiftX + bridge.left * first.parallax).toBeCloseTo(0);
    expect(fromRiver.shiftX + river.left * fromRiver.parallax).toBeCloseTo(0);
    expect(river.left + fromRiver.fadeOut[0]).toBeGreaterThanOrEqual(bridge.left + first.fadeIn[1]);
  });
});

describe('a long picture of the day', () => {
  it('starts on the left of the screen when its scene first shows', () => {
    const standing = dayLayers('stair', 534);

    expect(standing('mid', 0.5)).toMatchObject({ name: 'stair-mid', shiftX: -267, fade: true });
  });

  it('lets the forest sink as the heroes climb', () => {
    const sinks = STAIR_SCENE.layers.map(({ name, sinkY = 0 }) => [name, sinkY]);
    const { 'st-far': far, 'st-mid': mid, 'st-near': near } = Object.fromEntries(sinks);

    expect(far).toBeGreaterThan(mid);
    expect(mid).toBeGreaterThan(near);
    expect(near).toBeGreaterThan(0);
  });
});
