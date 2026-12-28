// a walk that goes as far as its feet do: a sprite with a `stride` (how far one round of its walk
// carries it) picks its frame by the way gone, whatever the pace, and backwards on a walk back
export function keepStride(fighter) {
  if (fighter.state === 'walk') {
    fighter.strode = (fighter.strode ?? 0) + fighter.vx * fighter.facing;
  }
}

export function strideFrame({ strode = 0 }, { stride, strips }) {
  const { frames } = strips.walk;
  const round = (((strode % stride) + stride) % stride) / stride;

  return ['walk', Math.floor(round * frames) % frames];
}
