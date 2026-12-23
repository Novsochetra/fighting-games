// how the ground laid in the kits deck, rubble and heap lies, as the game itself lays it out, so each can be
// painted for its own road (bm_kit_grounds.py reads what this writes); run it again when the road moves, from
// the worktree root:
//   node concepts/stages/beng-mealea/scripts/bm_kit_grounds.mjs && python bm_kits.py deck rubble heap
// The bank and the causeway keep the road they were painted for (bm_kit_grounds_moat.json): most of it is laid
// by a painting of its own now
import { writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const root = pathToFileURL(`${process.cwd()}/apps/web/games/steel-and-dust-2/`);
const load = (file) => import(new URL(file, root));
const { MISSIONS } = await load('src/data/missions/index.js');
const { stripLayer } = await load('src/render/tiles/auto-grid.js');
const { tilePlatforms } = await load('src/render/tiles/tile-stretches.js');

const TILE = 16;
const HEIGHT = 256;
const KITS = ['deck', 'rubble', 'heap'];
const OUT = new URL('./bm_kit_grounds.json', import.meta.url);

const { zones, terrain } = MISSIONS.find((mission) => mission.theme === 'bengMealea');
const tiles = zones.map((zone) => zone.tiles);
const columnOf = (x) => Math.round(x / TILE);

// the road's stretches of one zone's own kit run to the middle of the road between two zones
const reaches = zones.map((zone, i) => ({
  zone,
  from: i ? (zones[i - 1].right + zone.left) / 2 : 0,
  to: zones[i + 1] ? (zone.right + zones[i + 1].left) / 2 : zone.right + 300,
}));

function kitAt(x) {
  const worn = tiles
    .flatMap(({ materials }) => materials)
    .find(({ from, to }) => x >= from && x < to);
  const own = reaches.find(({ from, to }) => x >= from && x < to);

  return worn?.kit ?? own?.zone.tiles.kit;
}

function gridOf(first, last) {
  const [from, to] = [first * TILE, last * TILE];
  const layer = stripLayer(terrain, {
    fromColumn: first,
    toColumn: last,
    height: HEIGHT,
    masses: [...tiles.flatMap(({ blocks }) => blocks), ...tilePlatforms(terrain, { from, to })],
    hollows: tiles.flatMap(({ hollows }) => hollows),
  });

  return Array.from({ length: layer.rows }, (_, row) =>
    layer.data
      .slice(row * layer.columns + 1, (row + 1) * layer.columns - 1)
      .map((tile) => (tile > 0 ? '#' : '.'))
      .join(''),
  );
}

const lastColumn = columnOf(reaches.at(-1).to);
const kits = Array.from({ length: lastColumn }, (_, column) => kitAt(column * TILE + TILE / 2));

function stretchesOf(kit) {
  const found = [];
  kits.forEach((worn, column) => {
    if (worn !== `bm-${kit}`) {
      return;
    }

    const last = found.at(-1);
    if (last?.to === column) {
      last.to++;
    } else {
      found.push({ from: column, to: column + 1 });
    }
  });

  // with the ground of the neighbours, a column of it on each side
  return found
    .map(({ from, to }) => ({ first: from, rows: gridOf(from - 1, to + 1) }))
    .filter(({ rows }) => rows.some((row) => row.slice(1, -1).includes('#')));
}

const roads = Object.fromEntries(KITS.map((kit) => [kit, stretchesOf(kit)]));
writeFileSync(OUT, `${JSON.stringify(roads, null, 1)}\n`);
