import { EDGE, EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { groundAt } from '../../sim/stage/terrain.js';
import { HALF } from './auto-grid.js';
import { lipOf } from './auto-pieces.js';
import { shadeStrip } from './strip-depth.js';
import { drawFringes } from './strip-fringe.js';
import { drawJoins } from './strip-joins.js';
import { cellAt, closedSides, drawLips, drawStripCell } from './strip-rims.js';

const isOpen = (layer, index, row) => tileAt(layer, index, row) === EMPTY_TILE;

// what stands on a top and what hangs under an underside, kept to be drawn over every cell
function keepEdges(layer, { index, row, cell, look }, edges) {
  const { pieces } = cell;
  if (!pieces.lower && !(pieces.mask & EDGE.up) && isOpen(layer, index, row - 1)) {
    edges.lips.push({ cell, look, piece: lipOf(pieces.mask) });
  }

  if (!(closedSides(pieces) & EDGE.down) && isOpen(layer, index, row + 1)) {
    edges.undersides.push({ index, row, look });
  }
}

function drawCells(context, { layer, looks }) {
  const edges = { lips: [], undersides: [] };
  for (let index = 1; index < layer.columns - 1; index++) {
    const look = looks[layer.looks[index]];
    for (let row = 0; row < layer.rows; row++) {
      if (!isOpen(layer, index, row)) {
        const cell = cellAt(layer, index, row);
        drawStripCell(context, look, cell);
        keepEdges(layer, { index, row, cell, look }, edges);
      }
    }
  }

  return edges;
}

// a strip kit's cells and what hangs under every underside of them; gives back the lips its tops
// wear, to be drawn over the shade
export function layStripMass(context, { layer, looks }) {
  const { lips, undersides } = drawCells(context, { layer, looks });
  drawJoins(context, { layer, looks });
  drawFringes(context, layer, undersides);

  return lips;
}

// a stretch laid from a strip kit, on a sheet of its own: its mass, its shade with depth, then its
// lips. The lip of a floor deep in a hollow lies in the shade of the ground over it, as that floor
// does
export function drawStripGround(context, { layer, terrain, looks, masses }) {
  const lips = layStripMass(context, { layer, looks });
  const isDeep = ({ cell }) => cell.y > groundAt(terrain, cell.x + HALF);

  drawLips(context, lips.filter(isDeep));
  shadeStrip(context, { layer, terrain, looks, masses });
  drawLips(
    context,
    lips.filter((lip) => !isDeep(lip)),
  );
}
