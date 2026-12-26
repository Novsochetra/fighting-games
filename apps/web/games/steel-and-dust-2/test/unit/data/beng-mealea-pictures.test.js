import { readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { CAUSEWAY_PIECES } from '../../../src/data/backdrops/beng-mealea-causeway-pieces.js';
import { CROSSING_PIECES } from '../../../src/data/backdrops/beng-mealea-crossing-pieces.js';
import { FIELD_PIECES } from '../../../src/data/backdrops/beng-mealea-field-pieces.js';
import { numbered } from '../../../src/data/backdrops/beng-mealea-frames.js';
import { PASSAGES_PIECES } from '../../../src/data/backdrops/beng-mealea-passages-pieces.js';
import { ROOFS_PIECES } from '../../../src/data/backdrops/beng-mealea-roofs-pieces.js';
import { SANCTUARY_PIECES } from '../../../src/data/backdrops/beng-mealea-sanctuary-pieces.js';
import { PAINTED_BACKDROPS } from '../../../src/data/backdrops/index.js';
import { LAKE_SPRITES } from '../../../src/data/lake-sprites.js';
import { washNamed } from '../../../src/data/lake-washes.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { loadPaintedBackdrop } from '../../../src/render/scene/painted-backdrop.js';
import { picturesOfWater } from '../../../src/render/scene/wade-water.js';
import { placeHanger } from '../../../src/render/tiles/tile-dress.js';
import { tilePlatforms, undersidesOf } from '../../../src/render/tiles/stretch-pieces.js';
import { RecordingCanvas } from '../../support/recording-canvas.js';
import { TrackedImage } from '../../support/tracked-image.js';

const ASSETS = join(import.meta.dirname, '../../../assets');
const FOLDER = 'backdrops/beng-mealea';
const mission = MISSIONS.find((one) => one.theme === 'bengMealea');
const backdrop = PAINTED_BACKDROPS.bengMealea;
const PIECES = {
  causeway: CAUSEWAY_PIECES,
  crossing: CROSSING_PIECES,
  field: FIELD_PIECES,
  roofs: ROOFS_PIECES,
  passages: PASSAGES_PIECES,
  sanctuary: SANCTUARY_PIECES,
};

const images = [];
const loaded = loadPaintedBackdrop(
  {
    baseUrl: '',
    createCanvas: (width, height) => Object.assign(new RecordingCanvas(), { width, height }),

    createImage() {
      images.push(new TrackedImage());

      return images.at(-1);
    },
  },
  backdrop,
);

// these load by their own names, not through the zone's `fx`
const LAYERS = ['plate', 'layers', 'fronts', 'grade'];
const airOf = (scene) =>
  Object.fromEntries(
    Object.entries(backdrop.scenes[scene]).filter(([part]) => !LAYERS.includes(part)),
  );

const picturesIn = (folder) =>
  readdirSync(join(ASSETS, folder), { recursive: true })
    .filter((file) => file.endsWith('.png'))
    .map((file) => `assets/${folder}/${file}`);

// the names of the pictures anywhere in a scene's air: a lone one's, and those of a list of frames
const playedIn = (part) =>
  Object.entries(part ?? {}).flatMap(([key, value]) => {
    if (value && typeof value === 'object') {
      return playedIn(value);
    }

    return typeof value === 'string' && /^(name|sprite|cold|\d+)$/.test(key) ? [value] : [];
  });

// what the game's code asks for by names of its own: the wandering light, the smoke of a lamp gone out,
// and all that belongs to the Ap
const BY_CODE = [
  /^(moth|her-light|her-wait)-\d$/,
  /^her-(halo|pool)$/,
  /^smoke-out-\d$/,
  /^ap-(streak|lash)(-\d\d)?(-turned)?$/,
  /^ap-mist-(far|near)$/,
  /^ap-(burst|column|ring)-\d$/,
  /^dress\/heap-stone-(loose|corbel|lotus)(-broken)?$/,
  /^heap-(her-disc|hers-left|hers-right)$/,
];
// a weak stone has four frames, the block on a derrick's rope is one picture
const thingsOf = (zone) =>
  [...mission.slabs, ...mission.derricks]
    .filter(({ x }) => x > zone.left && x < zone.right)
    .flatMap(({ art }) => [art, ...numbered(art, 4)]);
const isAskedByCode = (picture) => BY_CODE.some((names) => names.test(picture));
const watersOf = (zone) =>
  mission.shallows
    .filter(({ wade, from, to }) => wade && from < zone.right && to > zone.left)
    .flatMap(({ water }) => picturesOfWater(water));

describe("Beng Mealea's pictures", () => {
  it('are each placed: every piece of dressing by a zone, a scene, a ride or a falling block', () => {
    const { scenes, rides, fallingBlocks, dress } = backdrop;
    const road = JSON.stringify([mission, scenes, rides, fallingBlocks]);

    expect(Object.keys(dress).filter((name) => !road.includes(`"${name}"`))).toEqual([]);
  });

  it('are all asked for, so none lies unused in its folder', () => {
    const asked = new Set(images.map(({ path }) => path));

    expect(picturesIn(FOLDER).filter((file) => !asked.has(file))).toEqual([]);
  });

  it('leave no sheet of the road unused among those of the lakes', () => {
    const asked = new Set(Object.values(LAKE_SPRITES).map(({ file }) => file));
    const ours = readdirSync(join(ASSETS, 'sprites/lake')).filter((file) => file.startsWith('bm-'));

    expect(ours.filter((file) => !asked.has(file))).toEqual([]);
  });

  it('hang every hanging piece, as one with no room is dropped without a word', () => {
    const { terrain } = mission;
    const dropped = mission.zones.flatMap((zone) => {
      const decks = tilePlatforms(terrain, { from: zone.left - 400, to: zone.right + 400 });
      const masses = undersidesOf(zone, [...zone.tiles.blocks, ...decks]);

      return zone.tiles.dress
        .filter((dress) => !placeHanger(dress, { terrain, masses, pieces: loaded.tiles.dress }))
        .map(({ name, x }) => `${zone.scene} ${name} at ${x - zone.left}`);
    });

    expect(dropped).toEqual([]);
  });
});

describe("the light and air of Beng Mealea's zones", () => {
  it.each(Object.entries(PIECES))(
    'play every picture the %s names, and name all they play',
    (scene, { fx }) => {
      const zone = mission.zones.find((one) => one.scene === scene);
      const inAir = playedIn(airOf(scene));
      const played = new Set([...inAir, ...thingsOf(zone), ...watersOf(zone)]);

      expect(fx.filter((name) => !played.has(name) && !isAskedByCode(name))).toEqual([]);
      expect([...new Set(inAir)].filter((name) => !fx.includes(name))).toEqual([]);
    },
  );
});

describe("the sheets of Beng Mealea's road", () => {
  const sceneAt = (x) => mission.zones.find(({ left, right }) => x >= left && x <= right).scene;

  it('have thorns and old spans only in the light of the zones where they stand', () => {
    const places = [
      ['bmThornFence', mission.fences, ['causeway', 'roofs', 'passages']],
      ['bmOldSpan', mission.fallingPlanks, ['causeway']],
    ];

    for (const [name, standing, inItsOwn] of places) {
      const { file, scenes } = LAKE_SPRITES[name];
      const where = new Set(standing.map(({ x }) => sceneAt(x)));
      const own = Object.keys(scenes);
      const others = [...where].filter((scene) => !own.includes(scene));

      expect(
        own.filter((scene) => !where.has(scene)),
        name,
      ).toEqual([]);
      expect(others, `${name}, ${file}`).toEqual(inItsOwn);
    }
  });

  it('fly no egrets of their own over the moat, whose scene has its own', () => {
    const lake = mission.terrain.water.find((span) => span.lake);

    expect(lake.egrets).toBe(false);
    expect(washNamed(lake.wash)).not.toHaveProperty('egret');
  });
});
