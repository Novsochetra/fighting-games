import { PUFF_LIMIT } from '../engine/limits.js';
import { mix } from '../lib/scalar.js';
import { offsetBetween } from '../lib/wrapped.js';

export const PUFF = { smoke: 0, fire: 1, soot: 2, spray: 3, spark: 4, flash: 5, ring: 6 };

function age(puff, seconds) {
  if (puff.delay > 0) {
    puff.delay -= seconds;
    return;
  }

  puff.age += seconds;
  const slow = Math.exp(-puff.drag * seconds);
  puff.speed[0] *= slow;
  puff.speed[1] = puff.speed[1] * slow - puff.fall * seconds;
  puff.speed[2] *= slow;
  puff.spot[0] += puff.speed[0] * seconds;
  puff.spot[1] += puff.speed[1] * seconds;
  puff.spot[2] += puff.speed[2] * seconds;
}

export function keepIf(list, test) {
  let kept = 0;
  for (const item of list) {
    if (test(item)) {
      list[kept] = item;
      kept += 1;
    }
  }

  list.length = kept;
}

export function createPuffCloud() {
  const puffs = [];
  const numbers = new Float32Array(PUFF_LIMIT * 8);

  return {
    add: (puff) => {
      if (puffs.length >= PUFF_LIMIT) {
        puffs.shift();
      }

      const basics = { age: 0, drag: 0, fall: 0, delay: 0, grow: 0.5, solidity: 1 };
      puffs.push({ ...basics, seed: Math.random(), ...puff });
    },

    update: (seconds) => {
      puffs.forEach((puff) => age(puff, seconds));
      keepIf(puffs, (puff) => puff.age < puff.life && puff.spot[1] > -4);
    },

    numbersFor: (eye) => {
      let count = 0;
      for (const puff of puffs) {
        if (puff.delay > 0) {
          continue;
        }

        const ratio = puff.age / puff.life;
        const size = mix(puff.from, puff.upto, ratio ** puff.grow);
        numbers.set(offsetBetween(eye, puff.spot), count * 8);
        numbers.set([size, puff.kind, ratio, puff.seed, puff.solidity], count * 8 + 3);
        count += 1;
      }

      return { numbers, count };
    },
  };
}
