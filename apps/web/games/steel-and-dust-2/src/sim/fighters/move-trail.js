import { strikeSprite } from '../hero-animation.js';

// a hero who fights with every weapon strikes in the same strips with all of them, so one entry by
// strip serves them all
export function moveTrailOf(trail, move) {
  const named = trail?.moves[move?.id];
  if (named || !trail?.strips || !move) {
    return named;
  }

  const drawn = trail.strips[strikeSprite(move)[0]];

  return { ...drawn, shadows: Boolean(drawn.shadows || move.afterimages) };
}
