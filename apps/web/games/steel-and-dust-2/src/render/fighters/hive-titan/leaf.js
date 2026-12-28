import { HIVE_TITAN_COLORS } from '../../../art/hive-titan-colors.js';
import { PIXEL, fineRect, snap } from '../../fx/fine-pixels.js';

// a leaf turns over as it flies; each row is how far from its middle it begins and how wide it is there, in
// screen pixels
const LEAF_TURNS = [
  [
    [-7, 5],
    [-6, 10],
    [-5, 12],
    [-2, 7],
  ],
  [
    [-2, 4],
    [-4, 7],
    [-5, 9],
    [-5, 8],
    [-4, 6],
    [-3, 3],
  ],
  [
    [0, 2],
    [-1, 4],
    [-2, 5],
    [-2, 5],
    [-2, 5],
    [-2, 4],
    [-1, 3],
    [-1, 2],
  ],
  [
    [-1, 4],
    [-3, 8],
    [-3, 9],
    [-2, 7],
    [0, 4],
  ],
];

export function drawLeaf(context, { x, y, turns, tone }) {
  const rows = LEAF_TURNS[turns % LEAF_TURNS.length];
  rows.forEach(([from, width], i) => {
    context.fillStyle = HIVE_TITAN_COLORS.leaves[i === 0 ? 3 : tone];
    const top = snap(y) + (i - rows.length / 2) * PIXEL;
    fineRect(context, { x: snap(x) + from * PIXEL, y: top, width: width * PIXEL, height: PIXEL });
  });
}
