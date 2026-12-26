import { existsSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { NEAK_PEAN as BACKDROP } from '../../../src/data/backdrops/neak-pean.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { COVERS } from '../../../src/data/missions/specs/25-neak-pean-tells.js';
import { NEAK_PEAN } from '../../../src/data/missions/specs/25-neak-pean.js';

const mission = MISSIONS.find((one) => one.theme === 'neakPean');
const theme = PAINTED_THEMES.neakPean;
const specs = NEAK_PEAN.zones;
const scenes = Object.entries(BACKDROP.scenes);
const folder = fileURLToPath(new URL('../../../assets/backdrops/neak-pean/', import.meta.url));
const missing = (names) =>
  names.filter(Boolean).filter((name) => !existsSync(`${folder}${name}.png`));

const airOf = ({ ambient, afterBoss = [] }) => [...ambient, ...afterBoss];

const framesOf = ({ frames = [], fall = {}, followers = [] }) => [
  ...frames,
  ...[fall.lip, fall.foam].filter(Boolean).flatMap((end) => end.frames),
  ...followers.flatMap(framesOf),
];

// no road draws these: the cutters cut other pictures from them
const CUT_FROM = `drowned-trunk kingfisher-0 kingfisher-1 lotus-a-0 lotus-a-1 lotus-a-2`
  .split(/\s+/)
  .map((name) => `dress/${name}`);

// a loop rests on this frame: there is no such picture, so nothing is drawn
const REST = 'air-off';

const picturesOf = ({ loops = [], swimmers = [], movers = [], lights = [], sprite }) =>
  [
    ...[...loops, ...swimmers, ...movers].flatMap(framesOf),
    ...lights.map(({ name }) => name),
    sprite,
  ].filter((name) => name !== REST);

const gradeColors = ({ grade }) =>
  [grade, grade.phaseTwo ?? {}].flatMap(({ multiply, sun, lift }) =>
    [multiply, sun, lift].filter(Boolean),
  );

describe("Neak Pean's pictures", () => {
  it('are all there for its rides: carriers, shafts, holes and openings', () => {
    const names = Object.values(BACKDROP.rides ?? {}).flatMap(
      ({ carrier = {}, shaft = { layers: [] }, hole, holeShaft, opening = {} }) => [
        carrier.name,
        carrier.lit,
        ...(carrier.frames ?? []).map(({ name }) => name),
        ...shaft.layers.flatMap(({ name, frames = [] }) => [name, ...frames]),
        hole,
        holeShaft,
        ...Object.values(opening),
      ],
    );

    expect(missing(names)).toEqual([]);
  });

  it('are all there for its painted light, its streams and its kits', () => {
    const flows = scenes.flatMap(([, { layers, fronts }]) =>
      [...layers, ...fronts].map(({ flow }) => flow?.name),
    );
    const strips = BACKDROP.tileKits.flatMap(({ name, fringe }) => [
      `fill-${name}`,
      ...(fringe ? [`fringe-${name}`] : []),
    ]);
    const lights = (BACKDROP.fx ?? []).map((name) => (name.includes('/') ? name : `fx/${name}`));

    expect(missing([...flows, ...strips, ...lights, 'glow-halo'])).toEqual([]);
  });

  // a picture the road never loads is skipped without a word
  it('are all loaded for its air', () => {
    for (const [name, scene] of scenes) {
      const played = airOf(scene).flatMap(picturesOf).filter(Boolean);

      expect(
        played.filter((picture) => !BACKDROP.fx.includes(picture)),
        name,
      ).toEqual([]);
    }
  });

  it('play every frame of every piece of dressing, and none lies unused', () => {
    const frames = Object.entries(BACKDROP.dress).flatMap(([name, piece]) => [
      piece.file ?? `dress/${name}`,
      piece.awake,
      ...(piece.frames ?? []),
    ]);
    const used = new Set([...frames, ...BACKDROP.fx, ...CUT_FROM]);
    const drawn = readdirSync(`${folder}dress`, { recursive: true })
      .filter((file) => file.endsWith('.png'))
      .map((file) => `dress/${file.replace('.png', '')}`);

    expect(missing([...frames, ...CUT_FROM])).toEqual([]);
    expect(drawn.filter((picture) => !used.has(picture))).toEqual([]);
  });
});

// a grade or a shade whose color the theme lacks is skipped without a word
describe("Neak Pean's colors", () => {
  it('has every wash and sun its scenes name', () => {
    for (const [name, scene] of scenes) {
      for (const [color] of gradeColors(scene)) {
        expect(theme.grade[color], `${name} ${color}`).toBeDefined();
      }
    }
  });

  it("has the shade of every kit's deep ground", () => {
    for (const { name, shade } of BACKDROP.tileKits) {
      expect(theme.ground.kitShades[shade], name).toBeDefined();
    }
  });
});

describe("Neak Pean's covers and ambushes", () => {
  it('are each big enough for a raider to crouch behind', () => {
    for (const [piece, { width, height }] of Object.values(COVERS)) {
      expect(width, piece).toBeGreaterThanOrEqual(30);
      expect(height, piece).toBeGreaterThanOrEqual(36);
      expect(BACKDROP.dress[piece], piece).toBeDefined();
    }
  });

  it('hide every raider behind a cover of his own zone', () => {
    for (const spec of specs) {
      const covers = (spec.covers ?? []).map(([at]) => at);
      for (const wave of (spec.waves ?? []).filter((one) => one.ambush === 'hide')) {
        expect(covers, spec.label).toEqual(expect.arrayContaining([wave.cover].flat()));
        expect(BACKDROP.dress[wave.tell.sprite].frames, spec.label).toBeDefined();
        expect(BACKDROP.dress[wave.tell.flush].frames, spec.label).toBeDefined();
      }
    }
  });

  it('leave some covers empty, so the player never knows which one hides a raider', () => {
    const covers = specs.flatMap((spec) => spec.covers ?? []);
    const hiding = specs.flatMap((spec) =>
      (spec.waves ?? []).filter((wave) => wave.ambush === 'hide'),
    );

    expect(hiding.length).toBeGreaterThan(0);
    expect(covers.length - hiding.length).toBeGreaterThanOrEqual(3);
  });
});

describe('the way through Neak Pean', () => {
  it('paints a scene for each of its places, in the order they are walked', () => {
    expect(Object.keys(BACKDROP.scenes)).toEqual(mission.zones.map(({ scene }) => scene));
  });

  it('is walked, but for the raft over the lake, the hoist down into the conduit and the well up', () => {
    const rides = mission.zones
      .filter(({ exit }) => exit)
      .map(({ scene, exit }) => [scene, exit.kind, exit.down]);

    expect(mission.zones.filter(({ lake }) => lake).map(({ scene }) => scene)).toEqual(['gallop']);
    expect(rides).toEqual([
      ['pools', 'lift', true],
      ['conduit', 'lift', false],
    ]);
  });

  it('is laid on the blocks of the world, whatever the left wall of a zone', () => {
    const cornersOf = ({ hollows = [] }, { left }) =>
      hollows.flatMap(([from, to]) => [left + from, left + to]);
    const corners = specs.flatMap((spec, index) => cornersOf(spec, mission.zones[index]));

    expect(corners.filter((x) => x % 16)).toEqual([]);
  });
});

describe('the water of Neak Pean', () => {
  const basinsOf = (scene) => specs.find((spec) => spec.scene === scene).flood.basins;

  it('lies in every place, and at more than one height where it is walked by', () => {
    expect(specs.every(({ flood }) => flood)).toBe(true);
    for (const scene of ['edge', 'causeway', 'pools']) {
      expect(basinsOf(scene).length, scene).toBeGreaterThan(0);
    }
  });

  it('stands full in two of the pools, and comes back to the emptied one once its bed is won', () => {
    const levels = basinsOf('pools').map(([, , level]) => level);
    const emptied = levels.find(Array.isArray);

    expect(levels.filter((level) => level === 48)).toHaveLength(2);
    expect(emptied.slice(0, 2)).toEqual([null, null]);
    expect(emptied[2]).toBeGreaterThan(0);
  });
});
