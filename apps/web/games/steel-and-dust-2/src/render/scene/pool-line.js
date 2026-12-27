// a little standing water has no whole line along its top (a span's `dashed`): it lies in lengths, none
// as long as the next, that draw together and apart
const DASHES = [9, 4, 14, 3, 6, 19, 5];
const GAPS = [4, 7, 3, 6];
const BETWEEN = 0.16;

function drawDashes(painter, span, tick) {
  let x = span.from;
  for (let turn = 0; x < span.to; turn++) {
    const long = DASHES[turn % DASHES.length] + Math.round(Math.sin(tick / 46 + turn * 2));
    painter.rect(x, span.level, Math.min(long, span.to - x), 1);
    x += long + GAPS[turn % GAPS.length];
  }
}

export function drawPoolLine(painter, span, { color, tick }) {
  painter.use(color).alpha(span.dashed ? BETWEEN : 1);
  painter.rect(span.from, span.level, span.to - span.from, 1);
  if (span.dashed) {
    painter.alpha(1);
    drawDashes(painter, span, tick);
  }
}
