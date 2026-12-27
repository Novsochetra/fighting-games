// wings spread low and breathing, for as long as he is spent
export const SPENT = [0, 1, 2, 3, 2, 1, 2, 3, 2, 1, 2, 3];

// frames of a strip played round and round, `ticks` each, for the `length` of a move
export function beating(frames, ticks, length) {
  const steps = Math.ceil(length / ticks);

  return {
    frameAt: Array.from({ length: steps }, (_, i) => i * ticks),
    frameOrder: Array.from({ length: steps }, (_, i) => frames[i % frames.length]),
  };
}
