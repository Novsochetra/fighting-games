import { existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { ARENA_LEDGES } from '../../../src/data/backdrops/tonle-sap-pool-places.js';
import { TONLE_SAP_KITS } from '../../../src/data/backdrops/tonle-sap-tiles.js';
import { TONLE_SAP } from '../../../src/data/backdrops/tonle-sap.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/tonle-sap');
// the dock's first column in the pool's painting
const DOCK = 576;
const SHARED = ['glow-halo'];
const TILES = ['kit', 'fill', 'fringe', 'mat', 'corner'];
const mission = MISSIONS.find(({ theme }) => theme === 'tonleSap');

const scenes = Object.values(TONLE_SAP.scenes);
const named = new Set(
  scenes
    .flatMap(({ plate, layers, fronts }) => [plate, ...layers, ...fronts])
    .map(({ name }) => name),
);
const pictures = (folder = '') =>
  readdirSync(join(FOLDER, folder))
    .filter((file) => file.endsWith('.png'))
    .map((file) => file.slice(0, -'.png'.length));

describe("the Tonle Sap's pictures", () => {
  it('are all there: every layer, and every light', () => {
    for (const name of named) {
      expect(existsSync(join(FOLDER, `${name}.png`)), name).toBe(true);
    }

    for (const name of TONLE_SAP.fx) {
      expect(existsSync(join(FOLDER, 'fx', `${name}.png`)), name).toBe(true);
    }
  });

  it('are all used: none of the old night road is left behind', () => {
    const isTile = (name) => TILES.some((part) => name.startsWith(`${part}-`));

    expect(
      pictures().filter((name) => !named.has(name) && !isTile(name) && !SHARED.includes(name)),
    ).toEqual([]);
    expect(pictures('fx').filter((name) => !TONLE_SAP.fx.includes(name))).toEqual([]);
  });

  it('lay the wreck and the pool in the colours of each, with a shade for each to sink into', () => {
    const [wreck, pool] = mission.zones.slice(-2).map(({ tiles }) => tiles.kit);
    expect([wreck, pool]).toEqual(['ts-hull', 'ts-hull-pool']);

    const { kitShades } = PAINTED_THEMES.tonleSap.ground;
    for (const { name, shade, backTone } of TONLE_SAP_KITS) {
      expect([kitShades[shade], kitShades[backTone]], name).not.toContain(undefined);
      for (const part of TILES) {
        expect(existsSync(join(FOLDER, `${part}-${name}.png`)), `${part}-${name}`).toBe(true);
      }
    }
  });

  it.each(ARENA_LEDGES)('carry a hero on $name just as far as its plate is painted', (ledge) => {
    const pool = mission.zones.at(-1);
    const [from, width, row] = ledge.plate;
    const decks = mission.terrain.platforms.map((deck) => [deck.x, deck.width]);
    expect(decks).toContainEqual([pool.left - DOCK + from, width]);

    const picture = readPngAlpha(join(FOLDER, `ts-${ledge.name}.png`));
    const isPainted = (x) => picture.alpha(x - ledge.x, row - ledge.top) > 0;
    const columns = Array.from({ length: width }, (_, i) => from + i);
    expect(columns.filter((x) => !isPainted(x))).toEqual([]);
  });
});
