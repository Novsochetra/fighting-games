import { EMPTY_TILE, tileAt } from '../../../../../packages/map/src/tile-grid.js';
import { courseOf } from './auto-courses.js';
import { HALF } from './auto-grid.js';
import { wrap } from './strip-cells.js';
import { TILE } from './tile-cells.js';

// the last row of the tops in a kit's runs is the joint they lie on
const JOINT_ROW = TILE * 2 - 1;

const isTopsFoot = ({ pieces: { lower, course } }) => lower && course.top === course.runTop;

function meetsOther(layer, { index, row, cell }, across) {
  const isLaid = tileAt(layer, index + across, row) !== EMPTY_TILE;

  return isLaid && courseOf(layer, index + across, row).top !== cell.pieces.course.top;
}

// a low top's stones run level into stones laid from another top's rows: its joint goes up at that end, or a stone
// would end in a cut there
export function drawLowEnds(context, layer, { index, row, cell, look }) {
  if (!look.tops || !isTopsFoot(cell)) {
    return;
  }

  const from = wrap(cell.x, look.tops.width);
  for (const across of [-1, 1]) {
    if (meetsOther(layer, { index, row, cell }, across)) {
      const x = across < 0 ? cell.x : cell.x + TILE - 1;
      context.drawImage(look.tops.image, from, JOINT_ROW, 1, 1, x, cell.y, 1, HALF);
    }
  }
}
