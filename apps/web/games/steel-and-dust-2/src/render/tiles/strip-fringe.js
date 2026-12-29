import { EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { lastOf } from '../../lib/lists.js';
import { HALF } from './auto-grid.js';
import { wrap } from './strip-cells.js';
import { drawFlows } from './strip-flow.js';
import { TILE } from './tile-cells.js';

// the strip starts this far up in the rim it hangs from, its root hidden there
const ROOT = 5;
// over a floor it stops this far up, clear of a hero's head, but never shorter than its tips
const CLEAR = 40;
const TIPS = 8;

// at the end of a run it grows from the rounded corner in, two rows a column
const END_GAP = 2;
const END_TIP = 7;
const END_SLOPE = 2;

const isOpen = (layer, index, row) => tileAt(layer, index, row) === EMPTY_TILE;
const isStone = (layer, index, row) => !isOpen(layer, index, row) && row < layer.rows;

function countDown(row, holds) {
  let rows = 0;
  while (holds(row + rows)) {
    rows++;
  }

  return rows;
}

function roomUnder(layer, { index, row }) {
  const rows = countDown(row + 1, (at) => isOpen(layer, index, at));
  const floor = row + 1 + rows < layer.rows;

  return floor ? Math.max(TIPS, rows * HALF - CLEAR) : Infinity;
}

const follows = (last, place) =>
  last?.row === place.row && last.index === place.index - 1 && last.look === place.look;

// undersides of one material side by side on one row are one run, which hangs no lower than its
// tightest column
function runsOf(layer, undersides) {
  const sorted = [...undersides].sort(
    (one, other) => one.row - other.row || one.index - other.index,
  );
  const runs = [];
  for (const place of sorted) {
    const run = lastOf(runs);
    if (follows(run && lastOf(run.places), place)) {
      run.places.push(place);
      run.room = Math.min(run.room, roomUnder(layer, place));
    } else {
      runs.push({ places: [place], room: roomUnder(layer, place) });
    }
  }

  return runs;
}

// how low the strip may hang so many columns in from an end of its run: from the corner of an open
// one, from the foot of the stone beside one that a step closes, and so all the way by a pillar
function endOf(layer, { index, row }) {
  if (isOpen(layer, index, row)) {
    return (inward) => (inward < END_GAP ? 0 : END_TIP + inward * END_SLOPE);
  }

  const foot = countDown(row + 1, (at) => isStone(layer, index, at)) * HALF;

  return (inward) => foot + END_TIP + inward * END_SLOPE;
}

// a kit whose painted sides have hollows (`hollow`, how deep) hangs its strip on over them: where a wall
// stands beside a run one would see through between the two
const intoWall = (layer, { index, row }, { shading }) =>
  isOpen(layer, index, row + 1) ? 0 : (shading.hollow ?? 0);

// where there is less room than the strip is tall its tips are kept and its root goes up into the
// rock, so nothing that hangs is ever cut across
function drawColumn(context, fringe, { x, y, room, limit }) {
  const { image, width, height } = fringe;
  const rows = Math.min(height, room);
  const shown = Math.min(rows, limit);
  if (shown > 0) {
    context.drawImage(image, wrap(x, width), height - rows, 1, shown, x, y, 1, shown);
  }
}

function drawRun(context, layer, { places, room }) {
  const [first, last] = [places[0], lastOf(places)];
  const { fringe } = first.look;
  if (!fringe) {
    return;
  }

  const ends = [
    { ...first, index: first.index - 1 },
    { ...last, index: last.index + 1 },
  ];
  const [fromLeft, fromRight] = ends.map((end) => endOf(layer, end));
  const [before, after] = ends.map((end) => intoWall(layer, end, first.look));
  const left = (layer.first + first.index) * TILE;
  const width = places.length * TILE;
  const y = (first.row + 1) * HALF - ROOT;

  for (let i = -before; i < width + after; i++) {
    const limit = Math.min(fromLeft(i), fromRight(width - 1 - i));
    drawColumn(context, fringe, { x: left + i, y, room: room + ROOT, limit });
  }
}

// a kit with pictures of its strip's `ends` hangs it in one flow along an arch (strip-flow.js)
export function drawFringes(context, layer, undersides) {
  const isFlowing = ({ look }) => Boolean(look.fringe && look.ends);
  const flowing = undersides.filter(isFlowing);
  drawFlows(context, layer, { undersides: flowing, roomUnder, root: ROOT });

  const level = undersides.filter((place) => !isFlowing(place));
  runsOf(layer, level).forEach((run) => drawRun(context, layer, run));
}
