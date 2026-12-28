import { EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { lastOf } from '../../lib/lists.js';
import { clamp, lerp } from '../../lib/math.js';
import { HALF } from './auto-grid.js';
import { wrap } from './strip-cells.js';
import { TILE } from './tile-cells.js';

// a kit with `ends` hangs its strip along an arch in one flow: its undersides that step by a block
// or less are one curve, so no tooth is cut where they step. Its open ends come from
// `ends-<name>.png`, four strips one under the other: each block of it painted as a run's left end,
// as its right end and as a run one block long, and the stone between a step and the curve under it
const STEP = 2;
const BANDS = { left: 0, right: 1, lone: 2, spandrel: 3 };

const isOpen = (layer, index, row) => tileAt(layer, index, row) === EMPTY_TILE;

const follows = (last, place) =>
  last.index === place.index - 1 &&
  last.look === place.look &&
  Math.abs(last.row - place.row) <= STEP;

export function flowsOf(undersides) {
  const sorted = [...undersides].sort(
    (one, other) => one.index - other.index || one.row - other.row,
  );
  const flows = [];
  for (const place of sorted) {
    const flow = flows.find((run) => follows(lastOf(run), place));
    if (flow) {
      flow.push(place);
    } else {
      flows.push([place]);
    }
  }

  return flows;
}

// a value each block has at its middle, eased from one middle to the next
function easedAt(values, x) {
  const at = clamp((x + 0.5) / TILE - 0.5, 0, values.length - 1);
  const before = Math.floor(at);
  const after = Math.min(values.length - 1, before + 1);

  return Math.round(lerp(values[before], values[after], at - before));
}

function bandOf(layer, flow, block) {
  const [first, last] = [flow[0], lastOf(flow)];
  const left = block === 0 && isOpen(layer, first.index - 1, first.row);
  const right = block === flow.length - 1 && isOpen(layer, last.index + 1, last.row);
  if (left && right) {
    return BANDS.lone;
  }

  if (left || right) {
    return left ? BANDS.left : BANDS.right;
  }

  return null;
}

// how far the stone over the curve goes on behind it, as the strip's own first rows may be clear
const LAP = 3;

function drawColumn(context, { fringe, ends }, { x, top, y, rows, band }) {
  const { height } = fringe;
  const sx = wrap(x, fringe.width);
  if (y > top) {
    const tall = Math.min(height, y - top + LAP);
    context.drawImage(ends.image, sx, BANDS.spandrel * height, 1, tall, x, top, 1, tall);
  }

  const image = band === null ? fringe.image : ends.image;
  const sy = (band ?? 0) * height + height - rows;
  context.drawImage(image, sx, sy, 1, rows, x, y, 1, rows);
}

// `roomUnder` is how many rows may hang under a place, `root` how far up in the rim the strip starts
export function drawFlows(context, layer, { undersides, roomUnder, root }) {
  for (const flow of flowsOf(undersides)) {
    const { look } = flow[0];
    const tops = flow.map(({ row }) => (row + 1) * HALF - root);
    const rooms = flow.map((place) => Math.min(look.fringe.height, roomUnder(layer, place) + root));
    const left = (layer.first + flow[0].index) * TILE;

    for (let i = 0; i < flow.length * TILE; i++) {
      const block = Math.floor(i / TILE);
      const band = bandOf(layer, flow, block);
      const column = {
        x: left + i,
        top: tops[block],
        y: easedAt(tops, i),
        rows: easedAt(rooms, i),
      };
      drawColumn(context, look, { ...column, band });
    }
  }
}
