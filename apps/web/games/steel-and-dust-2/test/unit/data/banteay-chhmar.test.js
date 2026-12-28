import { existsSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { BANTEAY_CHHMAR as BACKDROP } from '../../../src/data/backdrops/banteay-chhmar.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { COVERS } from '../../../src/data/missions/specs/27-banteay-chhmar-tells.js';
import { BANTEAY_CHHMAR } from '../../../src/data/missions/specs/27-banteay-chhmar.js';

const mission = MISSIONS.find((one) => one.theme === 'banteayChhmar');
const theme = PAINTED_THEMES.banteayChhmar;
const specs = BANTEAY_CHHMAR.zones;
const scenes = Object.entries(BACKDROP.scenes);
const folder = fileURLToPath(new URL('../../../assets/backdrops/banteay-chhmar/', import.meta.url));
const missing = (names) =>
  names.filter(Boolean).filter((name) => !existsSync(`${folder}${name}.png`));

const airOf = ({ ambient, phaseTwo = [], afterBoss = [] }) => [
  ...ambient,
  ...phaseTwo,
  ...afterBoss,
];

const framesOf = ({ frames = [], fall = {}, followers = [] }) => [
  ...frames,
  ...[fall.lip, fall.foam].filter(Boolean).flatMap((end) => end.frames),
  ...followers.flatMap(framesOf),
];

// a loop rests on this frame: there is no such picture, so nothing is drawn
const REST = 'air-off';

const picturesOf = ({ loops = [], swimmers = [], movers = [], lights = [], sprite }) =>
  [
    ...[...loops, ...swimmers, ...movers].flatMap(framesOf),
    ...lights.map(({ name }) => name),
    sprite,
  ].filter((name) => name !== REST);

describe("Banteay Chhmar's pictures", () => {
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
    const strips = BACKDROP.tileKits.flatMap(({ name }) => [`fill-${name}`, `fringe-${name}`]);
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
    const used = new Set([...frames, ...BACKDROP.fx]);
    const drawn = readdirSync(`${folder}dress`, { recursive: true })
      .filter((file) => file.endsWith('.png'))
      .map((file) => `dress/${file.replace('.png', '')}`);

    expect(missing(frames)).toEqual([]);
    expect(drawn.filter((picture) => !used.has(picture))).toEqual([]);
  });
});

// an effect whose color the theme lacks is skipped without a word
describe("Banteay Chhmar's colors", () => {
  it('has every tint and rim its raiders are lit in near the end of the sun', () => {
    const lit = Object.values(BACKDROP.eclipse.zones).flatMap(({ raiders }) => raiders ?? []);

    expect(lit.length).toBeGreaterThan(0);
    for (const { tint, rim } of lit) {
      expect(theme.tints).toHaveProperty(tint[0]);
      expect(theme.tints).toHaveProperty(rim);
    }
  });

  it('has every color its air is drawn in under another name', () => {
    for (const [name, scene] of scenes) {
      for (const { kind, color } of airOf(scene).filter((effect) => effect.color)) {
        expect(theme.ambient[color], `${name} ${kind} ${color}`).toBeDefined();
      }
    }
  });

  it("has the shade of every kit's deep ground", () => {
    for (const { name, shade } of BACKDROP.tileKits) {
      expect(theme.ground.kitShades[shade], name).toBeDefined();
    }
  });
});

describe("Banteay Chhmar's covers and ambushes", () => {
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

describe('the way through Banteay Chhmar', () => {
  it("goes from the dry baray to the sun's sanctuary over seven places, each with a scene of its own", () => {
    expect(mission.zones.map(({ scene }) => scene)).toEqual([
      'baray',
      'causeway',
      'moat',
      'gallery',
      'yard',
      'heart',
      'sanctuary',
    ]);
    expect(Object.keys(BACKDROP.scenes)).toEqual(mission.zones.map(({ scene }) => scene));
  });

  it('is walked, but for the boat over the moat, the rope-way down into the yard and the wheel hoist up the heap', () => {
    const rides = mission.zones
      .filter(({ exit }) => exit)
      .map(({ scene, exit }) => [scene, exit.kind, exit.down]);

    expect(mission.zones.filter(({ lake }) => lake).map(({ scene }) => scene)).toEqual(['moat']);
    expect(rides).toEqual([
      ['gallery', 'lift', true],
      ['yard', 'lift', false],
    ]);
  });

  it('is laid on the blocks of the world, whatever the left wall of a zone', () => {
    const cornersOf = ({ hollows = [] }, { left }) =>
      hollows.flatMap(([from, to]) => [left + from, left + to]);
    const corners = specs.flatMap((spec, index) => cornersOf(spec, mission.zones[index]));

    expect(corners.filter((x) => x % 16)).toEqual([]);
  });
});

describe('the fights of Banteay Chhmar', () => {
  const walked = specs.filter((spec) => !spec.boss && !spec.lake);

  it('come three to a zone, two of them out of hiding, and two on the moat by boat', () => {
    for (const { label, waves } of walked) {
      expect(waves, label).toHaveLength(3);
      expect(waves.filter((wave) => wave.ambush === 'hide').length, label).toBe(2);
    }

    const moat = specs.find((spec) => spec.lake);
    expect(moat.waves.map((wave) => wave.ambush)).toEqual(['boat', 'boat']);
  });

  it('bring three to five raiders each, none of them over the top of a wall', () => {
    for (const { label, waves } of specs.filter((spec) => spec.waves)) {
      for (const { kinds } of waves) {
        expect(kinds.length, label).toBeGreaterThanOrEqual(3);
        expect(kinds.length, label).toBeLessThanOrEqual(5);
      }
    }

    expect(BANTEAY_CHHMAR.noEntryOverWalls).toBe(true);
  });

  it('call out the soldiers of the wall only from the moat on, where they are carved', () => {
    const calls = (spec) => (spec.waves ?? []).flatMap((wave) => wave.kinds);
    const stone = specs.filter((spec) => calls(spec).some((kind) => kind.startsWith('stone')));

    expect(stone.map(({ scene }) => scene)).toEqual(['moat', 'gallery', 'heart']);
  });
});
