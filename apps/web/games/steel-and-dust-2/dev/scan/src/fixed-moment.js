const SEED = 1;
const FACTOR = 16807;
const MODULUS = 2 ** 31 - 1;

// every picture is taken at this tick, so what moves (a flame, a flag, water) stands the same in two
// pictures that overlap
export const SHOT_TICK = 600;

export function fixRandom(target) {
  let seed = SEED;
  target.Math.random = () => {
    seed = (seed * FACTOR) % MODULUS;

    return seed / MODULUS;
  };
}
