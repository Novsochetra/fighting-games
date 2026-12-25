import { along, dot, scale, size, unit } from '../vectors.js';
import { smooth } from '../../sim/core.js';

const STEEP = 0.8;
const LEAST_FACE = 0.03;

// a low sun would only light the rim of a hole in the roof, so its light is bent down into the
// cave: a shaft of light stands under every hole for as long as it is day
export function rayThrough({ kind, out }, sun) {
  const face = dot(sun, out);
  if (kind !== 'sky' || face >= STEEP) {
    return { way: sun, power: smooth(LEAST_FACE, LEAST_FACE + 0.2, face) };
  }

  const aside = along(sun, out, -face);
  const lean = scale(unit(aside), Math.sqrt(1 - STEEP * STEEP));

  return {
    way: size(aside) > 1e-4 ? along(lean, out, STEEP) : out,
    power: smooth(LEAST_FACE, 0.35, face),
  };
}
