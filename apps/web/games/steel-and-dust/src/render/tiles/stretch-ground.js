import { autoLayer } from './auto-grid.js';
import { drawAutoGround } from './auto-ground.js';
import { TILE } from './tile-cells.js';
import { kitPictures } from './tile-kits.js';
import { layGround } from './lay-ground.js';

// an atlas tall enough for rows 9 and 10 has the edge pieces
const EDGE_ROWS = 11;

const kitsOf = (kits, { kit, materials }) =>
  [kit, ...materials.map((material) => material.kit)].map((name) => kits[name]);

// the atlases an autotiled zone lays its grid in, by the grid's tile: its own kit's (1), then its
// materials' (2 on), each knowing whether it has odd stones and edge pieces; none until every one
// of them has loaded, as the stretch is laid only once
export function autoAtlases(kits, zoneTiles) {
  const used = kitsOf(kits, zoneTiles);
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

// a picture of a kit still loading holds the stretch back, as a stretch is laid only once
const settled = (kit) => kitPictures(kit).every((picture) => picture.settled);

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
  const { materials = zone.tiles.materials } = span;
  const worn = kitsOf(tiles.kits, { kit: zone.tiles.kit, materials });
  const isReady = atlases && worn.every((other) => other.ready && settled(other));

  return isReady ? { ...stretch, atlases, worn } : null;
}

// an autotiled stretch lays its ground, blocks and ledges as one grid, so a cave, a step and a
// floating ledge come out of the same block; any other lays its columns, then its blocks over them
export function drawStretchGround(context, { stretch, terrain, masses, shading, height }) {
  if (!shading?.autotile) {
    layGround(context, { stretch, terrain, masses, shading });

    return;
  }

  const { materials, hollows } = stretch.zone.tiles;
  const layer = autoLayer(terrain, {
    fromColumn: Math.floor(stretch.from / TILE),
    toColumn: Math.ceil(stretch.to / TILE),
    height,
    masses,
    materials,
    hollows,
  });

  drawAutoGround(context, { layer, terrain, atlases: stretch.atlases, shading });
}
