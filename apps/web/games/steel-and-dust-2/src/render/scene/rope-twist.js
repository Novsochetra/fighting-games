import { hangingRow } from './ferry-rope-hang.js';

// a rope twisted by hand: where it is lit, column and length, in every so many columns of it
const TWIST = 17;
const LIT = [
  [0, 2],
  [4, 3],
  [9, 2],
  [13, 2],
];
const isLit = (at) =>
  LIT.some(([start, length]) => at % TWIST >= start && at % TWIST < start + length);

// where it hangs steeper than a row a column, the rows between two lengths are filled, or it would lie in crumbs
function drawDrop(painter, { x, row, next, inks }) {
  const [top, foot] = [Math.min(row, next) + 1, Math.max(row, next)];
  if (foot <= top) {
    return;
  }

  painter.use(inks.edge).rect(x - 2, top, 1, foot - top + 1);
  for (let y = top; y < foot; y++) {
    painter.use(isLit(y) ? inks.light : inks.body).rect(x - 1, y, 1, 1);
  }
}

function drawLength(painter, { x, to, row, inks }) {
  painter.use(inks.edge).rect(x, row + 1, to - x, 1);
  painter.use(inks.body).rect(x, row, to - x, 1);
  painter.use(inks.light);
  for (let turn = Math.floor(x / TWIST) * TWIST; turn < to; turn += TWIST) {
    for (const [start, length] of LIT) {
      const [from, end] = [Math.max(turn + start, x), Math.min(turn + start + length, to)];
      if (end > from) {
        painter.rect(from, row, end - from, 1);
      }
    }
  }
}

// a column at a time its seams would show in a picture that shakes, and the rope would look dotted
export function drawTwistedStretch(painter, { hang, start, end, inks }) {
  let [x, row] = [start, hangingRow(hang, start)];
  for (let to = start + 1; to <= end; to++) {
    const next = to < end ? hangingRow(hang, to) : null;
    if (next !== row) {
      drawLength(painter, { x, to, row, inks });
      drawDrop(painter, { x: to, row, next: next ?? row, inks });
      [x, row] = [to, next];
    }
  }
}
