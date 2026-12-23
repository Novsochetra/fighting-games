import { VIEW_HEIGHT } from '../../config.js';

// each row drifts the other way and at its own pace, so the water reads as water and not as a
// painted band
const ROWS = [3, 6, 10, 15];
const DASH_EVERY = 17;
const ALPHA = 0.32;

function rippleRow(painter, span, { row, index, tick }) {
  const pace = (index % 2 ? -1 : 1) * (0.12 + index * 0.05);
  const shift = ((Math.floor(tick * pace) % DASH_EVERY) + DASH_EVERY) % DASH_EVERY;
  const length = 3 + (index % 3);

  for (let x = span.from + shift - DASH_EVERY; x < span.to; x += DASH_EVERY) {
    const from = Math.max(span.from, x);
    const to = Math.min(span.to, x + length);
    if (to > from) {
      painter.rect(from, row, to - from, 1);
    }
  }
}

export function drawPoolRipples(painter, span, { tick, color }) {
  painter.use(color).alpha(ALPHA);

  ROWS.forEach((below, index) => {
    const row = span.level + below;
    if (row < (span.foot ?? VIEW_HEIGHT)) {
      rippleRow(painter, span, { row, index, tick });
    }
  });
}
