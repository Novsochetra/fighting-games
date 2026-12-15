import { autoLayer } from './auto-grid.js';
import { drawAutoGround } from './auto-ground.js';
import { TILE } from './tile-cells.js';
import { layGround } from './lay-ground.js';

// an atlas tall enough for rows 9 and 10 has the edge pieces
const EDGE_ROWS = 11;

// the atlases an autotiled zone lays its grid in, by the grid's tile: its own kit's (1), then its
// materials' (2 on), each knowing whether it has odd stones and edge pieces; none until every one
// of them has loaded, as the stretch is laid only once
export function autoAtlases(kits, zoneTiles) {
  const used = [zoneTiles.kit, ...zoneTiles.materials.map(({ kit }) => kit)].map(
    (name) => kits[name],
  );

  const atlasOf = (kit) => ({
    image: kit.atlas,
    oddStones: Boolean(kit.shading?.oddStones),
    edgePieces: kit.atlas.height >= EDGE_ROWS * TILE,
  });

  return used.every((kit) => kit?.ready) ? [null, ...used.map(atlasOf)] : null;
}

// a block tile that failed to load leaves the kit's own cells to lay the ground, and a cap that
// failed leaves the wall's own tile on top
function blockPictures(kit) {
  const block = kit.block?.ready ? kit.block.image : null;
  const cap = block && kit.cap?.ready ? kit.cap.image : null;

  return { block, cap };
}

// a block or cap still loading holds the stretch back, as a stretch is laid only once
const settled = (kit) => [kit.block, kit.cap].every((picture) => !picture || picture.settled);

export function loadedStretch(tiles, zone, span) {
  const kit = zone.tiles && tiles.kits[zone.tiles.kit];
  if (!kit?.ready || !settled(kit)) {
    return null;
  }

  const stretch = { ...span, kit: kit.image, ...blockPictures(kit), shading: kit.shading, zone };
  if (!kit.shading?.autotile) {
    return stretch;
  }

  const atlases = autoAtlases(tiles.kits, zone.tiles);

  return atlases && { ...stretch, atlases };
}

// an autotiled stretch lays its ground, blocks and ledges as one grid, so a cave, a step and a
// floating ledge come out of the same block; any other lays its columns, then its blocks over them
export function drawStretchGround(context, { stretch, terrain, masses, shading, height }) {
  if (!shading?.autotile) {
    layGround(context, { stretch, terrain, masses, shading });

    return;
  }

  const fromColumn = Math.floor(stretch.from / TILE);
  const toColumn = Math.ceil(stretch.to / TILE);
  const { materials } = stretch.zone.tiles;
  const layer = autoLayer(terrain, { fromColumn, toColumn, height, masses, materials });

  drawAutoGround(context, { layer, terrain, atlases: stretch.atlases, shading });
}
