import { EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { HALF } from './auto-grid.js';
import { cellAt, drawStripCell } from './strip-rims.js';
import { TILE, tileHash } from './tile-cells.js';

// two materials meet in stones that reach into each other, a few rows each and up to this far
const REACH = 6;
const STONE_ROWS = 4;

const reachAt = (column, y) =>
  (tileHash(column, Math.floor(y / STONE_ROWS)) % (REACH * 2 + 1)) - REACH;

const isLaid = (layer, index, row) => tileAt(layer, index, row) !== EMPTY_TILE;

function jointRows(layer, index) {
  const rows = [];
  for (let row = 0; row < layer.rows; row++) {
    if (isLaid(layer, index - 1, row) && isLaid(layer, index, row)) {
      rows.push(row);
    }
  }

  return rows;
}

function stonesOver(joint, rows, side) {
  return rows.flatMap((row) =>
    [0, STONE_ROWS].flatMap((down) => {
      const y = row * HALF + down;
      const reach = reachAt(joint, y) * side;
      const x = side > 0 ? joint : joint - reach;

      return reach > 0 ? [[x, y, reach, STONE_ROWS]] : [];
    }),
  );
}

function layOver(context, { layer, look, index, rows, stones }) {
  context.save();
  context.beginPath();
  stones.forEach((stone) => context.rect(...stone));
  context.clip();
  rows.forEach((row) => drawStripCell(context, look, cellAt(layer, index, row)));
  context.restore();
}

function drawJoint(context, { layer, looks, index }) {
  const rows = jointRows(layer, index);
  const joint = (layer.first + index) * TILE;
  const [left, right] = [looks[layer.looks[index - 1]], looks[layer.looks[index]]];

  layOver(context, { layer, look: left, index, rows, stones: stonesOver(joint, rows, 1) });
  layOver(context, {
    layer,
    look: right,
    index: index - 1,
    rows,
    stones: stonesOver(joint, rows, -1),
  });
}

export function drawJoins(context, { layer, looks }) {
  for (let index = 1; index < layer.columns; index++) {
    if (looks[layer.looks[index]] !== looks[layer.looks[index - 1]]) {
      drawJoint(context, { layer, looks, index });
    }
  }
}
