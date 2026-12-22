import { EDGE, EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { finishSteps } from '../../lib/steps.js';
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

function drawColumn(context, layer, { index, look }, edges) {
  for (let row = 0; row < layer.rows; row++) {
    if (!isOpen(layer, index, row)) {
      const cell = cellAt(layer, index, row);
      drawStripCell(context, look, cell);
      keepEdges(layer, { index, row, cell, look }, edges);
    }
  }
}

// so many columns are about as much work as one shade or one lamp of the stretch
const COLUMNS_A_STEP = 8;

function* cellSteps(context, { layer, looks }) {
  const edges = { lips: [], undersides: [] };
  for (let index = 1; index < layer.columns - 1; index++) {
    drawColumn(context, layer, { index, look: looks[layer.looks[index]] }, edges);
    if (index % COLUMNS_A_STEP === 0) {
      yield;
    }
  }

  return edges;
}

// a strip kit's cells and what hangs under every underside of them; gives back the lips its tops
// wear, to be drawn over the shade
function* massSteps(context, { layer, looks }) {
  const { lips, undersides } = yield* cellSteps(context, { layer, looks });
  yield;

  drawJoins(context, { layer, looks });
  yield;

  drawFringes(context, layer, undersides);

  return lips;
}

export const layStripMass = (context, spec) => finishSteps(massSteps(context, spec));

// a stretch laid from a strip kit, on a sheet of its own: its mass, its shade with depth, then its
// lips. The lip of a floor deep in a hollow lies in the shade of the ground over it, as that floor
// does
export function* stripGroundSteps(context, { layer, terrain, looks, masses }) {
  const lips = yield* massSteps(context, { layer, looks });
  yield;

  const isDeep = ({ cell }) => cell.y > groundAt(terrain, cell.x + HALF);
  drawLips(context, lips.filter(isDeep));
  shadeStrip(context, { layer, terrain, looks, masses });
  yield;

  drawLips(
    context,
    lips.filter((lip) => !isDeep(lip)),
  );
}
