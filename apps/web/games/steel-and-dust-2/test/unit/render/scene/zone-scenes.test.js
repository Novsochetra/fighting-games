import { describe, expect, it } from 'vitest';
import { VIEW_WIDTH } from '../../../../src/config.js';
import { createPainter } from '../../../../src/render/painter.js';
import {
  drawZoneScenes,
  layerTiles,
  loadZoneScenes,
  sceneSpan,
  zoneScenePieces,
} from '../../../../src/render/scene/zone-scenes.js';
import { createRecordingContext } from '../../../support/recording-canvas.js';
import { lightStrength } from '../../../../src/render/scene/scene-lights.js';

const MISSION = {
  length: 3000,
  zones: [
    { left: 300, right: 1068 },
    { left: 1368, right: 2520 },
    { left: 2820, right: 3204 },
  ],
};
const layer = (width, parallax) => ({ image: { width }, parallax });

describe("a zone's own scene", () => {
  it('runs from halfway along the road before its zone to halfway along the road after it', () => {
    expect(sceneSpan(MISSION, 0)).toEqual({ from: -VIEW_WIDTH, to: 1218 });
    expect(sceneSpan(MISSION, 1)).toEqual({ from: 1218, to: 2670 });
    expect(sceneSpan(MISSION, 2)).toEqual({ from: 2670, to: 3000 + VIEW_WIDTH });
  });

  it('begins where its zone says instead, and the one before it ends there', () => {
    const [first, second, third] = MISSION.zones;
    const zones = [first, { ...second, sceneFrom: 1100 }, third];

    expect(sceneSpan({ ...MISSION, zones }, 0).to).toBe(1100);
    expect(sceneSpan({ ...MISSION, zones }, 1)).toEqual({ from: 1100, to: 2670 });
  });

  it('lays only whole copies of a layer, never past the end of its span', () => {
    const near = layer(200, 0.5);
    const span = { from: 1000, to: 2000 };
    const end = (cameraX) => (span.to - cameraX) * 0.5 + (VIEW_WIDTH / 2) * 0.5;

    for (const cameraX of [700, 1000, 1400, 1800]) {
      for (const x of layerTiles(near, span, cameraX)) {
        expect(x + 200).toBeLessThanOrEqual(Math.ceil(end(cameraX)));
      }
    }
  });

  it("meets the next zone's scene at the road between them when that road is mid-screen", () => {
    const near = layer(100, 0.45);
    const boundary = 1218;
    const cameraX = boundary - VIEW_WIDTH / 2;
    const [first] = layerTiles(near, { from: boundary, to: 2670 }, cameraX);

    expect(first).toBe(VIEW_WIDTH / 2);
  });

  it("stands a layer anchored on its zone with its left edge on the screen's left as the zone starts", () => {
    const court = layer(400, 0.5);
    const span = { from: 1218, to: 2670 };

    const [first] = layerTiles(court, span, 1368, 1368);
    const [later] = layerTiles(court, span, 1468, 1368);

    expect(first).toBe(0);
    expect(later).toBe(-50);
  });

  it('lays a single copy of a layer that stands once (`once`)', () => {
    const single = { image: { width: 100 }, parallax: 1, once: true };

    expect(layerTiles(single, { from: 0, to: 1000 }, 0, 0)).toEqual([0]);
  });

  it('skips the copies out of sight', () => {
    const tiles = layerTiles(layer(100, 1), { from: 0, to: 5000 }, 2000);

    expect(tiles.every((x) => x < VIEW_WIDTH && x + 100 > 0)).toBe(true);
    expect(tiles.length).toBeLessThanOrEqual(5);
  });
});

describe('a lamp glow', () => {
  it('breathes gently and never goes out', () => {
    const strengths = Array.from({ length: 200 }, (_, tick) => lightStrength(tick, 3));

    expect(Math.min(...strengths)).toBeGreaterThan(0.2);
    expect(Math.max(...strengths)).toBeLessThan(0.5);
    expect(new Set(strengths).size).toBeGreaterThan(10);
  });
});

describe('the zone scenes drawn together', () => {
  const image = (name) => ({ width: 300, height: 216, recordingId: () => `img(${name})` });
  const scene = (name, parallax, offsetY) => ({
    layers: [{ name, parallax, offsetY, ready: true, image: image(name), lights: [[10, 20]] }],
    fronts: [],
  });
  const halo = { ready: true, image: { width: 40, height: 40, recordingId: () => 'img(halo)' } };
  const zoneScenes = {
    byName: { market: scene('market', 0.45), lake: scene('lake', 0.25, 9) },
    halo,
  };
  const mission = {
    length: 3000,
    zones: [
      { left: 300, right: 1068, scene: 'market' },
      { left: 1368, right: 2520, scene: 'lake' },
    ],
  };

  function record(cameraX, own = {}) {
    const { context, log } = createRecordingContext(null);
    const look = { game: { tickCount: 0 }, backdrop: { zoneScenes }, cameraX, mission, ...own };
    drawZoneScenes(createPainter(context), () => {}, look, 'back');

    return log;
  }

  it("leave out under a ride's open sky a layer that stands near the road", () => {
    const drawn = (own) => record(1000, own).some((call) => call.startsWith('drawImage(img(lake)'));
    zoneScenes.byName.lake.layers[0].ride = false;

    expect(drawn({})).toBe(true);
    expect(drawn({ riding: true })).toBe(false);
    delete zoneScenes.byName.lake.layers[0].ride;
  });

  it('bring down with the zone ahead only the layers that stand near its road', () => {
    const names = (own) =>
      ['lake', 'market'].filter((name) =>
        record(1000, own).some((call) => call.startsWith(`drawImage(img(${name})`)),
      );
    zoneScenes.byName.lake.layers[0].ride = false;

    expect(names({ riding: 'grounded' })).toEqual(['lake']);
    expect(names({ riding: 'near' })).toEqual([]);
    delete zoneScenes.byName.lake.layers[0].ride;
  });

  it("draw the farther layer first, even when it is the next zone's", () => {
    const log = record(1000);
    const lake = log.findIndex((call) => call.startsWith('drawImage(img(lake)'));
    const market = log.findIndex((call) => call.startsWith('drawImage(img(market)'));

    expect(lake).toBeGreaterThan(-1);
    expect(lake).toBeLessThan(market);
  });

  it('set a layer and its lamps down by its offset', () => {
    const log = record(1000);
    const lake = log.find((call) => call.startsWith('drawImage(img(lake)'));
    const lampY = 20 + 9 - 20;

    expect(lake.endsWith(',9)')).toBe(true);
    expect(
      log.some((call) => call.startsWith('drawImage(img(halo)') && call.endsWith(`,${lampY})`)),
    ).toBe(true);
  });
});

describe('a layer drawn over the nearer ones', () => {
  const image = (name) => ({ width: 300, height: 216, recordingId: () => `img(${name})` });
  const placed = (name, parallax, order) => ({
    name,
    parallax,
    order,
    ready: true,
    image: image(name),
  });
  const zoneScenes = {
    byName: {
      moat: {
        layers: [placed('glass', 0.12, 0.61), placed('water', 0.6), placed('far', 0.12)],
        fronts: [],
      },
    },
    halo: { ready: false },
  };
  const mission = { length: 2000, zones: [{ left: 300, right: 1452, scene: 'moat' }] };

  it('takes its place by its `order` instead of its drift (a reflection on the water)', () => {
    const { context, log } = createRecordingContext(null);
    const look = { game: { tickCount: 0 }, backdrop: { zoneScenes }, cameraX: 400, mission };
    drawZoneScenes(createPainter(context), () => {}, look, 'back');
    const drawn = log
      .filter((call) => call.startsWith('drawImage(img('))
      .map((call) => call.slice(14, call.indexOf(')')));

    expect(drawn.indexOf('far')).toBeLessThan(drawn.indexOf('water'));
    expect(drawn.indexOf('water')).toBeLessThan(drawn.indexOf('glass'));
  });
});

describe("a road's painted light", () => {
  it('loads from its folder of fx and waits with the rest of the scenes', () => {
    const loaders = { createImage: () => ({}), baseUrl: '/', createCanvas: () => null };
    const zoneScenes = loadZoneScenes(loaders, { folder: 'kk', scenes: {}, fx: ['fx-orb'] });

    expect(zoneScenes.fx['fx-orb'].image.src).toBe('/assets/backdrops/kk/fx/fx-orb.png');
    expect(zoneScenePieces(zoneScenes)).toContain(zoneScenes.fx['fx-orb']);
  });
});

describe('the tints of a zone', () => {
  it('reach the fighters just as its data names them', () => {
    const loaders = { createImage: () => ({}), baseUrl: '/', createCanvas: () => null };
    const tints = {
      enemyTint: ['jade', 0.1],
      raiderTint: ['jade', 0.2],
      sunkTint: ['jade', 0.3],
      hitRim: 'moonlit',
      crowdRim: 'brass',
    };

    const { byName } = loadZoneScenes(loaders, { folder: 'np', scenes: { lake: tints } });

    expect(byName.lake).toMatchObject(tints);
  });
});
