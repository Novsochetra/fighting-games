import { existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { PHNOM_BANAN as BACKDROP } from '../../../src/data/backdrops/phnom-banan.js';
import { ENEMY_TYPES } from '../../../src/data/enemies/enemy-types.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { COVERS } from '../../../src/data/missions/specs/26-phnom-banan-tells.js';
import { PHNOM_BANAN } from '../../../src/data/missions/specs/26-phnom-banan.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { solidPictureProblems } from '../../support/solid-picture.js';

const mission = MISSIONS.find((one) => one.theme === 'phnomBanan');
const theme = PAINTED_THEMES.phnomBanan;
const specs = PHNOM_BANAN.zones;
const scenes = Object.entries(BACKDROP.scenes);
const folder = fileURLToPath(new URL('../../../assets/backdrops/phnom-banan/', import.meta.url));
const missing = (names) =>
  names.filter(Boolean).filter((name) => !existsSync(`${folder}${name}.png`));

const airOf = ({ ambient, phaseTwo = [], afterBoss = [] }) => [
  ...ambient,
  ...phaseTwo,
  ...afterBoss,
];

const gradeColors = ({ grade = {}, daybreak = {} }) =>
  [grade, grade.phaseTwo ?? {}, daybreak.grade ?? {}].flatMap(({ multiply, sun, lift, fadeTint }) =>
    [multiply, sun, lift, fadeTint].filter(Boolean),
  );

const tintsOf = ({ enemyTint, raiderTint, sunkTint }) =>
  [enemyTint, raiderTint, sunkTint?.tint].filter(Boolean);

describe("Phnom Banan's pictures", () => {
  it('are all there for its rides: carriers, shafts, holes and openings', () => {
    const names = Object.values(BACKDROP.rides).flatMap(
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
    const lights = BACKDROP.fx.map((name) => (name.includes('/') ? name : `fx/${name}`));

    expect(missing([...flows, ...strips, ...lights, 'glow-halo'])).toEqual([]);
  });

  it('are all there for every look its water has', () => {
    const strips = BACKDROP.floodLooks.flatMap((look) =>
      ['flood', 'flood-back', 'clear-line', 'clear-meets'].map((name) => `fx/${look}-${name}`),
    );
    const sheets = strips.flatMap((strip) => [0, 1, 2, 3].map((frame) => `${strip}-${frame}`));

    expect(missing(sheets)).toEqual([]);
  });

  it('play every frame of every piece of dressing', () => {
    const frames = Object.entries(BACKDROP.dress).flatMap(([name, piece]) => [
      piece.file ?? `dress/${name}`,
      piece.awake,
      ...(piece.frames ?? []),
    ]);

    expect(missing(frames)).toEqual([]);
  });
});

// an effect, a grade or a light whose color the theme lacks is skipped without a word
describe("Phnom Banan's colors", () => {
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

    for (const { name, shade, backTone } of BACKDROP.tileKits) {
      expect(theme.ground.kitShades[shade], name).toBeDefined();
      expect(theme.ground.kitShades[backTone], name).toBeDefined();
    }
  });
});

describe("Phnom Banan's covers and ambushes", () => {
  it('are each big enough for a raider to crouch behind', () => {
    // no raider hides on the summit, whose own low stones are seen over (`tower…`)
    const hiding = Object.keys(COVERS).filter((kind) => !kind.startsWith('tower'));
    for (const [piece, { width, height }] of hiding.map((kind) => COVERS[kind])) {
      expect(width, piece).toBeGreaterThanOrEqual(30);
      expect(height, piece).toBeGreaterThanOrEqual(36);
      expect(BACKDROP.dress[piece], piece).toBeDefined();
    }
  });

  it('hide one raider in every place but the towers, behind a cover of his own zone', () => {
    for (const spec of specs.filter(({ boss }) => !boss)) {
      const covers = spec.covers.map(([at]) => at);
      const hiding = spec.waves.filter((wave) => wave.ambush === 'hide');

      expect(hiding, spec.label).toHaveLength(1);
      expect(covers, spec.label).toContain(hiding[0].cover);
      expect(BACKDROP.dress[hiding[0].tell.sprite].frames, spec.label).toBeDefined();
      expect(BACKDROP.dress[hiding[0].tell.flush].frames, spec.label).toBeDefined();
    }
  });

  it('leave some covers empty, so the player never knows which one hides a raider', () => {
    const covers = specs.flatMap((spec) => spec.covers);
    const hiding = specs.flatMap((spec) =>
      (spec.waves ?? []).filter((wave) => wave.ambush === 'hide'),
    );

    expect(covers.length - hiding.length).toBeGreaterThanOrEqual(3);
  });
});

describe('the raiders of Phnom Banan', () => {
  const wavesOf = (scene) => specs.find((spec) => spec.scene === scene).waves;
  const kindsOf = (scene) => new Set(wavesOf(scene).flatMap(({ kinds }) => kinds));

  it('come in three waves of three or four to a place', () => {
    for (const spec of specs.filter(({ boss }) => !boss)) {
      expect(spec.waves, spec.label).toHaveLength(3);
      for (const { kinds } of spec.waves) {
        expect(kinds.length, spec.label).toBeGreaterThanOrEqual(3);
        expect(kinds.length, spec.label).toBeLessThanOrEqual(4);
      }
    }
  });

  it("meet him new ones where they live: the gong on the stair, the roof's in the cave, smoke in the Deep", () => {
    expect(kindsOf('stair')).toContain('gongman');
    expect(kindsOf('shrine')).toContain('hanger');
    expect(kindsOf('deep')).toContain('smoker');
    expect(ENEMY_TYPES.hanger.dropsIn).toBe(true);
  });

  it('never drop on him in the open, but only from a roof of rock', () => {
    for (const scene of ['river', 'bridge', 'stair']) {
      expect(kindsOf(scene).has('hanger'), scene).toBe(false);
    }
  });
});

describe('the way through Phnom Banan', () => {
  it('goes up the hill, down into it and up to its top over six places, each with a scene of its own', () => {
    expect(mission.zones.map(({ scene }) => scene)).toEqual([
      'river',
      'bridge',
      'stair',
      'shrine',
      'deep',
      'towers',
    ]);
    expect(Object.keys(BACKDROP.scenes)).toEqual(mission.zones.map(({ scene }) => scene));
  });

  it('is walked, but for the fall into the Deep and the hoist up out of it', () => {
    const rides = mission.zones
      .filter(({ exit }) => exit)
      .map(({ scene, exit }) => [scene, exit.kind, exit.down]);

    expect(rides).toEqual([
      ['shrine', 'fall', false],
      ['deep', 'lift', false],
    ]);
  });

  it('is laid on the blocks of the world, whatever the left wall of a zone', () => {
    const cornersOf = ({ hollows = [], blocks = [] }, { left }) =>
      [...hollows, ...blocks].flatMap(([from, to]) => [left + from, left + to]);
    const corners = specs.flatMap((spec, index) => cornersOf(spec, mission.zones[index]));

    expect(corners.filter((x) => x % 16)).toEqual([]);
  });

  it('shows stone where its fighters meet it, and air where they do not', () => {
    for (const zone of mission.zones) {
      expect(solidPictureProblems(mission, zone), zone.label).toEqual([]);
    }
  });

  it('begins on level, dry ground, and sets every crate down on level ground', () => {
    const levelFrom = (from, to) =>
      new Set(Array.from({ length: to - from + 1 }, (_, i) => groundAt(mission.terrain, from + i)))
        .size === 1;

    expect(levelFrom(0, 300)).toBe(true);
    for (const { x } of mission.crates) {
      expect(levelFrom(x - 12, x + 12), `a crate at ${x}`).toBe(true);
    }
  });

  it('never runs level for more than thirteen blocks', () => {
    const longest = mission.zones
      .filter(({ boss }) => !boss)
      .map((zone) => {
        let [most, run] = [0, 0];
        for (let x = zone.left; x < zone.right; x++) {
          run = groundAt(mission.terrain, x) === groundAt(mission.terrain, x - 1) ? run + 1 : 1;
          most = Math.max(most, run);
        }

        return [zone.scene, most];
      });

    expect(longest.filter(([, run]) => run > 13 * 16)).toEqual([]);
  });
});

describe('the water of Phnom Banan', () => {
  const basinsOf = (scene) => specs.find((spec) => spec.scene === scene).flood?.basins ?? [];

  it('lies in every place but on the hill-top, and never in the first three hundred steps', () => {
    expect(specs.filter(({ flood }) => !flood).map(({ scene }) => scene)).toEqual(['towers']);
    expect(basinsOf('river').every(([from]) => from > 0)).toBe(true);
  });

  it('steps down the rimstone terraces, each basin over the next', () => {
    const terraces = basinsOf('shrine').slice(0, 5);
    const levels = terraces.map(([, , level]) => level);

    expect(terraces).toHaveLength(5);
    expect([...levels].sort((one, two) => two - one)).toEqual(levels);
    terraces.slice(1).forEach(([from], i) => expect(from).toBe(terraces[i][1]));
  });
});
