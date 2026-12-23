// how the ground of the two zones laid in `bm-roof` and `bm-pass` lies, as the game itself lays it out,
// for the kits that are painted for their road (bm_kit_road.py reads what this writes); run it again when
// the road moves, from the worktree root:
//   node concepts/stages/beng-mealea/scripts/bm_kit_road.mjs && python bm_kits.py roof pass
import { writeFileSync } from 'node:fs';
import { pathToFileURL } from 'node:url';

const root = pathToFileURL(`${process.cwd()}/apps/web/games/steel-and-dust-2/`);
const load = (file) => import(new URL(file, root));
const { MISSIONS } = await load('src/data/missions/index.js');
const { stripLayer } = await load('src/render/tiles/auto-grid.js');
const { tilePlatforms } = await load('src/render/tiles/tile-stretches.js');

const TILE = 16;
const HEIGHT = 256;
const OUT = new URL('./bm_kit_road.json', import.meta.url);

const { zones, terrain } = MISSIONS.find((mission) => mission.theme === 'bengMealea');
const zoneOf = (kit) => zones.findIndex((zone) => zone.tiles.kit === kit);
const worn = (kit) =>
  zones.flatMap((zone) => zone.tiles.materials.filter((material) => material.kit === kit));

const roofs = zones[zoneOf('bm-roof')];
const passages = zones[zoneOf('bm-pass')];
// each kit's own stretch of the road: the gallery begins in the field's last blocks, and the passages
// take the road under the fall
const SPANS = {
  roof: { from: worn('bm-roof')[0].from, to: roofs.right },
  pass: { from: roofs.right, to: passages.right },
};

function rowsOf({ from, to }) {
  const [first, last] = [Math.floor(from / TILE), Math.ceil(to / TILE)];
  const tiles = zones.map((zone) => zone.tiles);
  const layer = stripLayer(terrain, {
    fromColumn: first,
    toColumn: last,
    height: HEIGHT,
    masses: [...tiles.flatMap(({ blocks }) => blocks), ...tilePlatforms(terrain, { from, to })],
    hollows: tiles.flatMap(({ hollows }) => hollows),
  });
  const rows = Array.from({ length: layer.rows }, (_, row) =>
    layer.data
      .slice(row * layer.columns + 1, (row + 1) * layer.columns - 1)
      .map((tile) => (tile > 0 ? '#' : '.'))
      .join(''),
  );

  return { first, rows };
}

const roads = Object.entries(SPANS).map(([kit, span]) => [kit, rowsOf(span)]);
writeFileSync(OUT, `${JSON.stringify(Object.fromEntries(roads), null, 2)}\n`);
