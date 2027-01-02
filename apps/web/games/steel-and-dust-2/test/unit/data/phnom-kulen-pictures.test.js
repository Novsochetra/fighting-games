import { existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { PAINTED_THEMES } from '../../../src/art/painted-themes/index.js';
import { PHNOM_KULEN_KITS } from '../../../src/data/backdrops/phnom-kulen-tiles.js';
import { PHNOM_KULEN } from '../../../src/data/backdrops/phnom-kulen.js';
import { MISSIONS } from '../../../src/data/missions/index.js';
import { groundAt } from '../../../src/sim/stage/terrain.js';
import { readPngAlpha } from '../../support/png-alpha.js';

const FOLDER = join(import.meta.dirname, '../../../assets/backdrops/phnom-kulen');
const SHARED = ['glow-halo'];
const TILES = ['kit', 'fill', 'fringe', 'mat', 'corner'];
const mission = MISSIONS.find(({ theme }) => theme === 'phnomKulen');

const scenes = Object.values(PHNOM_KULEN.scenes);
const named = new Set(
  scenes
    .flatMap(({ plate, layers, fronts }) => [plate, ...layers, ...fronts])
    .map(({ name }) => name),
);
const pictures = (folder = '') =>
  readdirSync(join(FOLDER, folder))
    .filter((file) => file.endsWith('.png'))
    .map((file) => file.slice(0, -'.png'.length));

// what is beside the fight is as near as the road, so its paint is where its decks are
const besideTheFight = (zone) =>
  PHNOM_KULEN.scenes[zone.scene].layers
    .filter(({ parallax, once }) => parallax === 1 && once)
    .map(({ name, shiftX, offsetY }) => ({
      left: zone.left + shiftX,
      top: offsetY,
      picture: readPngAlpha(join(FOLDER, `${name}.png`)),
    }));

// and some of it stands on the ground as the road's dressing: the timbers of the cave's tunnel
const setOnTheGround = (zone) =>
  zone.tiles.dress.map(({ name, x, raise }) => {
    const picture = readPngAlpha(join(FOLDER, 'dress', `${name}.png`));

    return { left: x, top: groundAt(mission.terrain, x) - raise - picture.height, picture };
  });

const isPainted = (pieces, x, y) =>
  pieces.some(({ left, top, picture }) => {
    const [column, row] = [x - left, y - top];
    const isInside = column >= 0 && column < picture.width && row >= 0 && row < picture.height;

    return isInside && picture.alpha(column, row) > 0;
  });

// stone that hangs is laid of tiles, and is its own floor
const isOnABlock = ({ blocks = [] }, deck) =>
  blocks.some(({ from, to, top }) => deck.x >= from && deck.x < to && top === deck.y);

describe("Phnom Kulen's pictures", () => {
  it('are all there: every layer, and every light and animal', () => {
    for (const name of named) {
      expect(existsSync(join(FOLDER, `${name}.png`)), name).toBe(true);
    }

    for (const name of PHNOM_KULEN.fx) {
      expect(existsSync(join(FOLDER, 'fx', `${name}.png`)), name).toBe(true);
    }
  });

  it('are all used: none of the old golden road is left behind', () => {
    const isTile = (name) => TILES.some((part) => name.startsWith(`${part}-`));
    const laid = new Set(mission.zones.flatMap(({ tiles }) => tiles.dress).map(({ name }) => name));

    expect(
      pictures().filter((name) => !named.has(name) && !isTile(name) && !SHARED.includes(name)),
    ).toEqual([]);
    expect(pictures('fx').filter((name) => !PHNOM_KULEN.fx.includes(name))).toEqual([]);
    expect(pictures('dress').filter((name) => !laid.has(name))).toEqual([]);
  });

  it('lay each ground with all its parts, and a shade for it and its back wall', () => {
    const { kitShades } = PAINTED_THEMES.phnomKulen.ground;
    for (const { name, shade, backTone } of PHNOM_KULEN_KITS) {
      expect([kitShades[shade], kitShades[backTone]], name).not.toContain(undefined);
      for (const part of TILES) {
        expect(existsSync(join(FOLDER, `${part}-${name}.png`)), `${part}-${name}`).toBe(true);
      }
    }
  });
});

describe.each(mission.zones.filter(({ boss }) => !boss))('the high ways of $label', (zone) => {
  const pieces = [...besideTheFight(zone), ...setOnTheGround(zone)];
  const decks = mission.terrain.platforms.filter(({ x }) => x >= zone.left - 300 && x < zone.right);

  it('carry a hero only where something is painted under his feet', () => {
    for (const deck of decks.filter((one) => !isOnABlock(zone.tiles, one))) {
      const columns = Array.from({ length: deck.width }, (_, i) => deck.x + i);
      const bare = columns.filter(
        (x) => ![0, 1, 2, 3].some((under) => isPainted(pieces, x, deck.y + under)),
      );
      expect(bare.length / deck.width, `at ${deck.x}, ${deck.y}`).toBeLessThanOrEqual(0.2);
    }
  });
});
