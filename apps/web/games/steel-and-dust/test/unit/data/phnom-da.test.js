import { existsSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { PHNOM_DA as BACKDROP } from '../../../src/data/backdrops/phnom-da.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { PHNOM_DA } from '../../../src/data/missions/specs/21-phnom-da.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomDa');
const theme = PAINTED_THEMES.phnomDa;
const specs = PHNOM_DA.zones;
const scenes = Object.entries(BACKDROP.scenes);
const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-da/', import.meta.url));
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

const picturesOf = ({ loops = [], swimmers = [], lights = [], sprite }) => [
  ...[...loops, ...swimmers].flatMap(framesOf),
  ...lights.map(({ name }) => name),
  sprite,
];

const gradeColors = ({ grade = {}, daybreak = {} }) =>
  [grade, grade.phaseTwo ?? {}, daybreak.grade ?? {}].flatMap(({ multiply, sun, lift, fadeTint }) =>
    [multiply, sun, lift, fadeTint].filter(Boolean),
  );

const tintsOf = ({ enemyTint, raiderTint, sunkTint }) =>
  [enemyTint, raiderTint, sunkTint?.tint].filter(Boolean);

describe("Phnom Da's pictures", () => {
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
    const decks = Object.values(BACKDROP.decks).map(({ file }) => file);
    const used = new Set([...frames, ...decks, ...BACKDROP.fx]);
    const drawn = readdirSync(`${folder}dress`, { recursive: true })
      .filter((file) => file.endsWith('.png'))
      .map((file) => `dress/${file.replace('.png', '')}`);

    expect(missing(frames)).toEqual([]);
    expect(drawn.filter((picture) => !used.has(picture))).toEqual([]);
  });
});

// an effect, a grade or a light whose color the theme lacks is skipped without a word
describe("Phnom Da's colors", () => {
  it('has every wash, sun and tint its scenes name', () => {
    for (const [name, scene] of scenes) {
      for (const [color] of gradeColors(scene)) {
        expect(theme.grade[color], `${name} ${color}`).toBeDefined();
      }

      for (const [color] of tintsOf(scene)) {
        expect(theme.tints[color], `${name} ${color}`).toBeDefined();
      }
    }
  });

  it('has every color its air is drawn in under another name', () => {
    for (const [name, scene] of scenes) {
      for (const { kind, color } of airOf(scene).filter((effect) => effect.color)) {
        expect(theme.ambient[color], `${name} ${kind} ${color}`).toBeDefined();
      }
    }
  });

  it("has every light its zones lay and the shade of every kit's deep ground", () => {
    const lights = mission.zones.flatMap((zone) => zone.lights ?? []);
    for (const { color } of lights.filter((light) => light.color)) {
      expect(theme.lights[color], color).toBeDefined();
    }

    for (const { name, shade } of BACKDROP.tileKits) {
      expect(theme.ground.kitShades[shade], name).toBeDefined();
    }
  });
});

describe("Phnom Da's covers and ambushes", () => {
  it('are each big enough for the raider who crouches behind it', () => {
    for (const { covers = [], waves = [] } of specs) {
      const hiding = waves.flatMap((wave) => (wave.ambush === 'hide' ? wave.cover : []));
      for (const [, piece, { width, height }] of covers.filter(([at]) => hiding.includes(at))) {
        expect(width, piece).toBeGreaterThanOrEqual(30);
        expect(height, piece).toBeGreaterThanOrEqual(36);
        expect(BACKDROP.dress[piece], piece).toBeDefined();
      }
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

describe('the way through Phnom Da', () => {
  it('goes from the fields to the court over seven places, each with a scene of its own', () => {
    expect(mission.zones.map(({ scene }) => scene)).toEqual([
      'fields',
      'canal',
      'village',
      'cut',
      'cave',
      'terraces',
      'court',
    ]);
  });

  it('is walked, but for the fall into the cave, the hoist out of it and the last lift', () => {
    const rides = mission.zones
      .filter(({ exit }) => exit)
      .map(({ scene, exit }) => [scene, exit.kind]);

    expect(rides).toEqual([
      ['cut', 'fall'],
      ['cave', 'lift'],
      ['terraces', 'lift'],
    ]);
  });
});
