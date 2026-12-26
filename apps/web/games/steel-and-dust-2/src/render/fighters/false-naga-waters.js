import { VIEW_HEIGHT } from '../../config.js';
import {
  isInOpenPool,
  lakeLine,
  waterLines,
  waterOverIt,
  watersOf,
} from '../../sim/bosses/false-naga-places.js';

export function clipped(painter, addShapes, draw) {
  const { context } = painter;
  context.save();
  context.beginPath();
  addShapes(context);
  context.clip();
  draw();
  context.restore();
}

const topOf = (game, x) => Math.round(waterOverIt(game, x)) + 1;

// the vault of an arch comes down beside its piers: how far under the water's line it still hides it,
// a pixel at a time from the pier
const RING = [18, 9, 7, 5, 3, 2, 1];

function bandsOfArch({ left, right, top }) {
  const sides = RING.flatMap((hides, i) => [
    { left: left + i, right: left + i + 1, top: top + hides },
    { left: right - i - 1, right: right - i, top: top + hides },
  ]);

  return [...sides, { left: left + RING.length, right: right - RING.length, top }];
}

const bandsOfPools = (game) =>
  watersOf(game).flatMap(({ left, right }) => {
    const middle = (left + right) / 2;
    const band = { left, right, top: topOf(game, middle) };

    return isInOpenPool(game, middle) ? [band] : bandsOfArch(band);
  });

// the lake's own line, which its long dark shape swims under all along the screen
export const lineOfTheDeep = (game) => Math.round(lakeLine(game)) + 1;

export const underTheLine = (game) => (context) =>
  waterLines(game).forEach(({ from, to, line }) =>
    context.rect(from, line + 1, to - from, VIEW_HEIGHT - line),
  );

const under = (bands) => (context) =>
  bands.forEach(({ left, right, top }) => context.rect(left, top, right - left, VIEW_HEIGHT - top));

// a ring and a splash lie on the water they come from: what of them stands over its line is seen in the
// open pool, and only a little of it under a vault. None of it ever lies on a stone
const OVER_LINE = { open: 60, vault: 4 };

export function clipToPools(painter, game, draw) {
  const bands = bandsOfPools(game).map(({ left, right, top }) => ({
    left,
    right,
    top: top - (isInOpenPool(game, left + 1) ? OVER_LINE.open : OVER_LINE.vault),
  }));
  clipped(painter, under(bands), draw);
}
