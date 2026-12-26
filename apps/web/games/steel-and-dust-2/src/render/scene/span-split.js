import { SPLIT_COLORS } from '../../art/heap-colors.js';

const DEPTH = 9;
const BAR = { width: 30, height: 3, up: 11, inset: 3 };
const NEARLY = 0.7;
// how often it jerks a pixel aside, in ticks, as the split goes deeper
const JERKS = [
  [0.75, 2],
  [0.5, 4],
  [0.25, 7],
  [0, 12],
];

const jerksEvery = (share) => JERKS.find(([from]) => share >= from)[1];

export function tremblingPlank(plank, split, tick) {
  return split && tick % jerksEvery(split.share) === 0 ? { ...plank, x: plank.x + 1 } : plank;
}

export function drawSpanSplit(painter, plank, split) {
  if (!split) {
    return;
  }

  const x = Math.round(split.x);
  const depth = 1 + Math.round(split.share * DEPTH);
  painter.use(SPLIT_COLORS.fresh).rect(x - 1, plank.y, 3, depth);
  painter.use(SPLIT_COLORS.gap).rect(x, plank.y, 1, depth);

  const { width, height, up, inset } = BAR;
  const left = split.facing > 0 ? x + inset : x - inset - width;
  const top = plank.y - up;
  const { nearly, filled, edge, trough } = SPLIT_COLORS;
  painter.use(edge).rect(left - 1, top - 1, width + 2, height + 2);
  painter.use(trough).rect(left, top, width, height);
  painter
    .use(split.share > NEARLY ? nearly : filled)
    .rect(left, top, Math.ceil(width * split.share), height);
}
