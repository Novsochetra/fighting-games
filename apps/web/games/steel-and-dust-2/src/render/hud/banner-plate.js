import { HUD_COLORS } from '../../art/hud-colors.js';
import { textWidth } from '../text/draw-text.js';

const CLEAR = 0.6;
const AROUND = { aside: 12, over: 5, under: 6 };
const EASES = 6;
// its ends step in, so that it lies behind the words as a ribbon does and not as a box
const ENDS = [4, 8];

// a dark plate behind gold words, for a banner that asks for one: over gold and honey stone the dark
// edge of its letters is not enough
export function drawBannerPlate(painter, { banner, age, over }) {
  const { plate } = banner.place ?? {};
  if (!plate) {
    return;
  }

  const { x, y, scale } = banner.place;
  const half = Math.round(
    (textWidth(banner.text, scale) / 2 + AROUND.aside) * Math.min(1, age / EASES),
  );
  const top = y - AROUND.over - over;
  const high = 5 * scale + AROUND.over + AROUND.under + over;
  painter
    .alpha(CLEAR)
    .use(HUD_COLORS[plate])
    .rect(x - half, top, half * 2, high);
  ENDS.forEach((end, i) => {
    const inset = 3 * (i + 1);
    for (const left of [x - half - end, x + half + end - 4]) {
      painter.rect(left, top + inset, 4, high - inset * 2);
    }
  });

  painter.alpha(CLEAR * 0.9).use(HUD_COLORS.plateLine);
  painter.rect(x - half + 4, top + 1, half * 2 - 8, 1);
  painter.rect(x - half + 4, top + high - 2, half * 2 - 8, 1);
  painter.alpha(1);
}
