import { TOPPLE, giveOf, toppleSpan } from '../../data/topples.js';
import { clamp } from '../../lib/math.js';

// how long the air takes to settle after a tower or a tree comes down across a gap
const SETTLES = 240;

export const sinceFall = (game) =>
  Math.min(
    Infinity,
    ...(game?.topples ?? [])
      .filter((topple) => Number.isFinite(topple.landedAt))
      .map((topple) => game.tickCount - topple.landedAt),
  );

// dust and light with `stirs` thicken that many times as something great lands, then ease back
export function stirOf(stirs, game) {
  if (!stirs) {
    return 1;
  }

  return 1 + (stirs - 1) * clamp(1 - sinceFall(game) / SETTLES, 0, 1);
}

// how long each state of a falling thing began after it gave way
const BEGAN = {
  giving: () => 0,
  falling: giveOf,
  down: (topple) => giveOf(topple) + TOPPLE.fall,
};

export const fallsOf = (game) =>
  (game?.topples ?? [])
    .filter(({ state }) => state in BEGAN)
    .map((topple) => ({ ...toppleSpan(topple), since: BEGAN[topple.state](topple) + topple.time }));
