export const TAU = Math.PI * 2;
export const DEGREE = Math.PI / 180;

export const clamp = (value, low, high) => Math.min(high, Math.max(low, value));
export const mix = (from, to, amount) => from + (to - from) * amount;
export const wrap = (value, size) => ((value % size) + size) % size;
export const turnBetween = (from, to) => wrap(to - from + Math.PI, TAU) - Math.PI;

export const approach = (from, to, rate, seconds) =>
  from + (to - from) * (1 - Math.exp(-rate * seconds));

export function smooth(low, high, value) {
  const ratio = clamp((value - low) / (high - low), 0, 1);

  return ratio * ratio * (3 - 2 * ratio);
}
