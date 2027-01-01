import { smoothstep } from '../../lib/math.js';

function shareAt([from, to], offset) {
  return smoothstep((offset - from) / (to - from));
}

const fainter = (pieces, share) =>
  pieces.map((piece) => ({ ...piece, alpha: (piece.alpha ?? 1) * share }));

function strengthened(effect, share) {
  if (effect.lights) {
    return { ...effect, lights: fainter(effect.lights, share) };
  }

  if (effect.loops) {
    return { ...effect, loops: fainter(effect.loops, share) };
  }

  return effect.count === undefined
    ? { ...effect, alpha: (effect.alpha ?? 1) * share }
    : { ...effect, count: Math.round(effect.count * share) };
}

// air that thickens as the road goes on (`gathers: [from, to]`, the screen's left end by the zone's own
// offsets): nothing before the first, all of it from the second on, as a storm comes nearer
export const gatheredAir = (effects, offset) =>
  effects.map((effect) =>
    effect.gathers ? strengthened(effect, shareAt(effect.gathers, offset)) : effect,
  );

// air that comes in all at once over a moment, not with the road: `share` of the way there
export const risingAir = (effects, share) =>
  share < 1 ? effects.map((effect) => strengthened(effect, share)) : effects;
