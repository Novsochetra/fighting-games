import { FX_COLORS } from '../../../art/fx-colors.js';
import { drawLakeFrame } from '../lake-sprites.js';

// from tie to tie with the rope drawn straight, and how far one flower is from the next
const LENGTH = 98;
const EVERY = 2.6;
// which flower of the sheet comes after which along the rope: no two alike side by side, one wilted
const STRUNG = [0, 3, 1, 5, 2, 4, 0, 5, 6, 3, 1, 4, 2];
const WATER = 196;
const SWING = { rate: 0.19, by: 3 };
// its reflection, flatter than it hangs and well under him in strength: no flower is told apart in it,
// it is one dull line in a few pieces, each so many flowers long, that thin out to both their ends
const MIRROR = {
  flat: 0.6,
  alpha: 0.5,
  slides: 1.1,
  pieces: [
    [2, 11],
    [14, 23],
    [27, 34],
  ],
  ends: 2,
};

const flowerAt = (i) => STRUNG[i % STRUNG.length];

export const sagOf = (apart) => Math.sqrt(Math.max(1, (3 * apart * (LENGTH - apart)) / 8));

export function flowersOf({ from, to, tick }) {
  const apart = Math.hypot(to.x - from.x, to.y - from.y);
  const sag = sagOf(Math.min(apart, LENGTH - 1)) + SWING.by * Math.sin(tick * SWING.rate);
  const count = Math.max(2, Math.round(LENGTH / EVERY));

  return Array.from({ length: count + 1 }, (_, i) => {
    const share = i / count;
    const x = from.x + (to.x - from.x) * share;
    const y = from.y + (to.y - from.y) * share + 4 * sag * share * (1 - share);

    return { x, y, under: y > WATER };
  });
}

export function drawGarland(painter, { from, to, sheets, tick }) {
  const { context } = painter;
  flowersOf({ from, to, tick }).forEach(({ x, y, under }, i) => {
    context.globalAlpha = under ? 0.45 : 1;
    drawLakeFrame(context, sheets, { name: 'npMarigolds', frame: flowerAt(i), x, y });
  });
  context.globalAlpha = 1;
}

export function mirrorLine({ from, to, tick, shake }) {
  const flowers = flowersOf({ from, to, tick });

  return MIRROR.pieces.flatMap(([first, last]) =>
    flowers.slice(first, last + 1).flatMap(({ x, y, under }, i, { length }) => {
      if (under) {
        return [];
      }

      const down = (WATER - y) * MIRROR.flat;
      const slide = Math.sin(down * 0.5 + tick * 0.11) * MIRROR.slides * shake;
      const isEnd = Math.min(i, length - 1 - i) < MIRROR.ends;

      return [{ x: Math.round(x + slide), y: Math.round(WATER + 3 + down), isEnd }];
    }),
  );
}

export function drawGarlandMirror(painter, { clear = 1, ...rope }) {
  const alpha = MIRROR.alpha * clear;
  for (const { x, y, isEnd } of mirrorLine(rope)) {
    painter.alpha(isEnd ? alpha / 2 : alpha);
    painter.use(FX_COLORS.marigoldSunk).rect(x - 1, y, 3, 1);
    if (!isEnd) {
      painter.use(FX_COLORS.marigoldDeep).rect(x - 1, y + 1, 3, 1);
    }
  }

  painter.alpha(1);
}
