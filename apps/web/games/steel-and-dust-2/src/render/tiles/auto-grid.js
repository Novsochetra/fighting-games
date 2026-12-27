import { EMPTY_TILE } from '../../../../../packages/map/src/tile-grid.js';
import { GROUND_Y } from '../../config.js';
import { TILE } from './tile-cells.js';
import { surfaceOf } from './tile-ground.js';

// a grid row of an autotiled stretch is half a block: the heights step by half a block
export const HALF = TILE / 2;

// the stretch's columns, and one more on either side so its ends meet what lies past them
function emptyLayer({ fromColumn, toColumn, height }) {
  const columns = toColumn - fromColumn + 2;
  const rows = Math.ceil(height / HALF);

  return {
    tileSize: TILE,
    columns,
    rows,
    first: fromColumn - 1,
    // the rows a whole block starts on, as the road's own ground line does
    phase: (GROUND_Y / HALF) % 2,
    data: new Array(columns * rows).fill(EMPTY_TILE),
  };
}

function fillRows(layer, { index, from, to, tile }) {
  for (let row = Math.max(0, from); row < Math.min(layer.rows, to); row++) {
    layer.data[row * layer.columns + index] = tile;
  }
}

// the material a spot is laid in: the zone's own kit (1) unless a stretch of it names another
// (`materials`, 2 and on)
export const materialAt = (materials, x) =>
  materials.findIndex(({ from, to }) => x >= from && x < to) + 2 || 1;

const materialOf = (materials, column) => materialAt(materials, column * TILE + TILE / 2);

function layGround(layer, { terrain, materials }) {
  for (let index = 0; index < layer.columns; index++) {
    const column = layer.first + index;
    const surface = surfaceOf(terrain, column);
    if (Number.isFinite(surface)) {
      const tile = materialOf(materials, column);
      fillRows(layer, { index, from: Math.round(surface / HALF), to: layer.rows, tile });
    }
  }
}

// a block standing free of the ground fills the columns it covers, as the older kits lay it
function layMass(layer, { mass, materials }) {
  const first = Math.floor(mass.from / TILE);
  const last = Math.ceil(mass.to / TILE) - 1;
  for (let column = Math.max(first, layer.first); column <= last; column++) {
    const index = column - layer.first;
    if (index < layer.columns) {
      const [from, to] = [Math.round(mass.top / HALF), Math.round(mass.bottom / HALF)];
      fillRows(layer, { index, from, to, tile: materialOf(materials, column) });
    }
  }
}

// the ground over a hollow ends in the air: its columns are open from its underside (`bottom`)
// down to its own `floor`
function cutHollow(layer, { from, to, bottom, floor }) {
  for (let index = 0; index < layer.columns; index++) {
    const x = (layer.first + index) * TILE + TILE / 2;
    if (x >= from && x < to) {
      const [top, foot] = [Math.round(bottom / HALF), Math.round(floor / HALF)];
      fillRows(layer, { index, from: top, to: foot, tile: EMPTY_TILE });
    }
  }
}

export function autoLayer(terrain, { fromColumn, toColumn, height, ...spec }) {
  const { masses = [], materials = [], hollows = [] } = spec;
  const layer = emptyLayer({ fromColumn, toColumn, height });

  layGround(layer, { terrain, materials });
  hollows.forEach((hollow) => cutHollow(layer, hollow));
  masses.forEach((mass) => layMass(layer, { mass, materials }));

  return layer;
}

function underPicture(layer, { hollows = [], masses = [] }, index) {
  const x = (layer.first + index) * TILE + TILE / 2;
  const painted = [
    ...hollows.filter(({ bare }) => bare),
    ...masses.filter(({ paintedUnder }) => paintedUnder),
  ];

  return painted.some(({ from, to }) => x >= from && x < to);
}

// a strip kit's grid is one mass whatever it is laid in, so two materials meet with no edge
// between them: each column only knows which of them it wears (`looks`). Its courses are counted
// from each run's own top (`ownCourses`), as its fill keeps the joints level by itself, so a cap
// is never cut through at a half step. Nothing hangs in its `bare` columns, whose undersides are pictures
export function stripLayer(terrain, { openTreads = false, ...spec }) {
  const layer = autoLayer(terrain, spec);
  const looks = Array.from({ length: layer.columns }, (_, index) =>
    materialOf(spec.materials ?? [], layer.first + index),
  );

  const data = layer.data.map((tile) => (tile === EMPTY_TILE ? EMPTY_TILE : 1));

  const bare = looks.map((_, index) => underPicture(layer, spec, index));

  return { ...layer, data, looks, bare, ownCourses: true, openTreads };
}
