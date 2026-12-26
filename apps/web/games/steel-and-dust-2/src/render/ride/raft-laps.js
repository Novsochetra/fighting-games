import { CLEAR_WATER_COLORS } from '../../art/clear-water-colors.js';
import { hashInt } from '../../lib/math.js';

// how far past the raft's ends the brimming lake laps along the paving's edge
const PAST = 8;
const DASH = 6;
const PACE = 14;
// the laps are gone when the raft is this much of the way down
const CALM = 0.8;
// [rows over the paving, how many dashes of ten are seen, color]: a few wet strokes on the stones
// while it lies there, and the lake's own foam as it slips in
const AT_REST = [[1, 2, 'foamBody']];
const SLIPPING = [
  [1, 5, 'foamBody'],
  [2, 3, 'foamLight'],
  [3, 2, 'foamBody'],
  [4, 1, 'foamLight'],
];

const seedOf = (i, beat) => hashInt(i * 131 + beat * 17) % 10;

function drawLap(painter, { lap, x, count, floor, beat }) {
  const [up, seen, color] = lap;
  painter.use(CLEAR_WATER_COLORS[color]);
  for (let i = 0; i < count; i++) {
    const seed = seedOf(i + up * 41, beat + (i % 3));
    if (seed < seen) {
      painter.rect(x + i * DASH + (seed % 3), floor - up, 2 + (seed % 5), 1);
    }
  }
}

// the lake stands to the brim between the raft and the paving, wets the stones' edge, and closes
// over the raft; `x` and `wide` are the raft's
export function drawLaps(painter, { x, wide, floor, share, tick }) {
  const count = Math.ceil((wide + PAST * 2) / DASH);
  const beat = Math.floor(tick / PACE);
  painter.alpha(Math.min(1, Math.max(0, (CALM - share) / 0.3)));
  for (const lap of share > 0 ? SLIPPING : AT_REST) {
    drawLap(painter, { lap, x: x - PAST, count, floor, beat });
  }

  painter.alpha(1);
}
