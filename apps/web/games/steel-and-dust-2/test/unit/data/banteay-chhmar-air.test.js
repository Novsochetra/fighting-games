import { existsSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { describe, expect, it } from 'vitest';
import { picturesOf } from '../../../src/data/backdrops/banteay-chhmar-air-make.js';
import { BANTEAY_CHHMAR_DROWNED } from '../../../src/data/backdrops/banteay-chhmar-drowned.js';
import { BANTEAY_CHHMAR } from '../../../src/data/backdrops/banteay-chhmar.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { BC_AMBIENT } from '../../../src/render/scene/ambient/bc-kinds.js';

const FOLDER = fileURLToPath(new URL('../../../assets/backdrops/banteay-chhmar/', import.meta.url));
const mission = MISSIONS.find(({ theme }) => theme === 'banteayChhmar');
const scenes = Object.entries(BANTEAY_CHHMAR.scenes);
// the engine's own kinds the air borrows, beside its own
const KINDS = new Set(['loops', 'swimmers', 'hideTell', ...Object.keys(BC_AMBIENT)]);

const fileOf = (name) => join(FOLDER, name.includes('/') ? `${name}.png` : `fx/${name}.png`);

const effectsOf = (scene) => [
  ...scene.ambient,
  ...(scene.afterBoss ?? []),
  ...scene.layers.flatMap((layer) => layer.airBehind ?? []),
];

describe("Banteay Chhmar's air", () => {
  it('moves something in every zone of the mission', () => {
    const still = mission.zones.filter(
      ({ scene }) => effectsOf(BANTEAY_CHHMAR.scenes[scene]).length < 3,
    );

    expect(still).toEqual([]);
  });

  it('asks only for kinds the engine knows', () => {
    const kinds = scenes.flatMap(([, scene]) => effectsOf(scene).map(({ kind }) => kind));

    expect(kinds.filter((kind) => !KINDS.has(kind))).toEqual([]);
  });

  it('has a file for every picture it plays, and loads it', () => {
    const asked = [...new Set(scenes.flatMap(([, scene]) => picturesOf(effectsOf(scene))))];

    expect(asked.length).toBeGreaterThan(60);
    expect(asked.filter((name) => !existsSync(fileOf(name)))).toEqual([]);
    expect(asked.filter((name) => !BANTEAY_CHHMAR.fx.includes(name))).toEqual([]);
  });

  it('puts the spillway behind the causeway wall', () => {
    const wall = BANTEAY_CHHMAR.scenes.causeway.layers.find(({ name }) => name === 'causeway-near');

    expect(picturesOf(wall.airBehind)).toContain('bc-arch-b-0');
  });
});

describe("what lies under Banteay Chhmar's water", () => {
  it('names only pieces of dressing there are, in zones of the mission', () => {
    const pieces = Object.values(BANTEAY_CHHMAR_DROWNED).flatMap(({ things = [] }) =>
      things.map(([, name]) => name),
    );
    const names = mission.zones.map(({ scene }) => scene);

    expect(pieces.filter((name) => !BANTEAY_CHHMAR.dress[name])).toEqual([]);
    expect(Object.keys(BANTEAY_CHHMAR_DROWNED).filter((name) => !names.includes(name))).toEqual([]);
  });
});
