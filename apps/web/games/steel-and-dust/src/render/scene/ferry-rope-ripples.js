import { FX_COLORS } from '../../art/fx-colors.js';
import { LAKE } from '../../data/boats.js';

const BEAT_TICKS = 9;
const DRIPS = [6, 15, 27];
const DRIP_TICKS = 26;
// a rope hauled along cuts the water like a stem: a V of broken strokes trails off it, the way it came
// from, its far arm short and level, its near one falling away toward the eye
const ARMS = [
  { back: 2, down: 0, width: 4, alpha: 0.95 },
  { back: 7, down: 1, width: 4, alpha: 0.8 },
  { back: 12, down: 2, width: 5, alpha: 0.6 },
  { back: 19, down: 3, width: 4, alpha: 0.4 },
  { back: 4, down: -2, width: 5, alpha: 0.7 },
  { back: 12, down: -3, width: 6, alpha: 0.4 },
];

function drawV(painter, { x, beat }) {
  for (const { back, down, width, alpha } of ARMS) {
    painter.alpha(alpha).rect(x - back - width - beat, LAKE.level + down, width, 1);
  }

  painter.alpha(1).rect(x - 1, LAKE.level, 3, 1);
}

function drawRing(painter, { x, beat }) {
  const half = 4 + beat * 2;
  painter
    .alpha(0.75)
    .rect(x - half + 2, LAKE.level - 1, half * 2 - 3, 1)
    .rect(x - half - 1, LAKE.level, 3, 1)
    .rect(x + half - 1, LAKE.level, 3, 1);
  painter
    .alpha(0.5)
    .rect(x - half + 2, LAKE.level + 1, 3, 1)
    .rect(x + half - 4, LAKE.level + 1, 3, 1);
}

function drawDrips(painter, { x, side, tick, rowAt }) {
  DRIPS.forEach((back, i) => {
    const age = (tick + i * 9) % DRIP_TICKS;
    const column = x - side * back;
    const row = rowAt(column) + 2 + Math.floor((age * age) / 40);
    if (row < LAKE.level - 1) {
      painter.alpha(0.7 * (1 - age / DRIP_TICKS)).rect(column, row, 1, 2);
    }
  });
}

// where the rope goes in, laid over the flood's sheet, which closes over whatever is behind it
export function drawRopeRipples(painter, { entries, hauled, tick, rowAt }) {
  const beat = Math.floor(tick / BEAT_TICKS) % 3;
  painter.use(FX_COLORS.siltFoam);
  for (const { x, side } of entries) {
    if (hauled) {
      drawV(painter, { x, beat });
    } else {
      drawRing(painter, { x, beat });
    }

    drawDrips(painter, { x, side, tick, rowAt });
  }

  painter.alpha(1);
}
