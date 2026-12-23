import { SAW_CUT_COLORS } from '../../art/heap-colors.js';

const DEPTH = 9;
const BAR = { width: 30, height: 3, up: 11, inset: 3 };
const NEARLY = 0.7;
// how often it jerks a pixel aside, in ticks, as the saw goes deeper
const JERKS = [
  [0.75, 2],
  [0.5, 4],
  [0.25, 7],
  [0, 12],
];

const jerksEvery = (share) => JERKS.find(([from]) => share >= from)[1];

export function tremblingPlank(plank, cut, tick) {
  return cut && tick % jerksEvery(cut.share) === 0 ? { ...plank, x: plank.x + 1 } : plank;
}

// the cut going down through the boards, and a bar on the span that fills with it: full, it drops
export function drawSawCut(painter, plank, cut) {
  if (!cut) {
    return;
  }

  const x = Math.round(cut.x);
  const depth = 1 + Math.round(cut.share * DEPTH);
  painter.use(SAW_CUT_COLORS.fresh).rect(x - 1, plank.y, 3, depth);
  painter.use(SAW_CUT_COLORS.gap).rect(x, plank.y, 1, depth);

  const { width, height, up, inset } = BAR;
  const left = cut.facing > 0 ? x + inset : x - inset - width;
  const top = plank.y - up;
  const { nearly, sawn, edge, trough } = SAW_CUT_COLORS;
  painter.use(edge).rect(left - 1, top - 1, width + 2, height + 2);
  painter.use(trough).rect(left, top, width, height);
  painter
    .use(cut.share > NEARLY ? nearly : sawn)
    .rect(left, top, Math.ceil(width * cut.share), height);
}
