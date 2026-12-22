import { clamp, mix } from '../../lib/scalar.js';

export const blend = (from, to, amount) => [
  mix(from[0], to[0], amount),
  mix(from[1], to[1], amount),
  mix(from[2], to[2], amount),
];

export function crownColor([low, middle, high], { crown, tone }, tall) {
  const crest = clamp(crown / tall + tone / 40 - 0.25, 0, 1) * 2;

  return crest < 1 ? blend(low, middle, crest) : blend(middle, high, crest - 1);
}
