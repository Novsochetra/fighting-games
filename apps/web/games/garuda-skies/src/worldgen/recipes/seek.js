import { TILE } from '../../config.js';
import { TAU } from '../../lib/scalar.js';

export const anywhere = (random) => ({ x: random() * TILE, z: random() * TILE });

export const around = ({ x, z }, reach, random) => {
  const angle = random() * TAU;
  const gap = Math.sqrt(random()) * reach;

  return { x: x + Math.cos(angle) * gap, z: z + Math.sin(angle) * gap };
};

export function scatterProps({ random, count, tries, accept }) {
  const found = [];

  for (let i = 0; i < tries && found.length < count; i++) {
    const prop = accept(anywhere(random));
    if (prop) {
      found.push(prop);
    }
  }

  return found;
}

const RING = 16;

export function highestBank({ x, z }, reach, heightAt) {
  let best = { tall: 0, angle: 0 };

  for (let i = 0; i < RING; i++) {
    const angle = (i / RING) * TAU;
    const tall = heightAt(x + Math.sin(angle) * reach, z + Math.cos(angle) * reach);
    if (tall > best.tall) {
      best = { tall, angle };
    }
  }

  return best;
}
