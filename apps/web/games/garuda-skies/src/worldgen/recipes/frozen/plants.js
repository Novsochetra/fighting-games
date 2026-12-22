import { TILE } from '../../../config.js';
import { smooth } from '../../../lib/scalar.js';
import { fractal } from '../../noise.js';
import { glacier, lake } from './courses.js';
import { HAMLETS } from './places.js';

const CLEARING = 130;

export const SPECIES = { bare: 0, pine: 1, frosted: 2 };

const between = (random, low, high) => low + random() * (high - low);

function isHamlet(mapX, mapY) {
  return HAMLETS.some(([x, y]) => {
    const gapX = mapX * TILE - x;
    const gapY = mapY * TILE - y;

    return gapX * gapX + gapY * gapY < CLEARING * CLEARING;
  });
}

export function woodland({ mapX, mapY, height, slope }) {
  if (height < 4 || height > 420 || isHamlet(mapX, mapY)) {
    return 0;
  }

  const wood = fractal(mapX, mapY, { period: 11, octaves: 4, salt: 191, gain: 0.55 });

  return smooth(-0.1, 0.04, wood - slope * 0.08 - smooth(130, 420, height) * 0.4);
}

export function tree(spot) {
  const { mapX, mapY, height, shore, slope, random } = spot;
  if (shore < 14 || slope > 1.25 || random() > woodland(spot) * 0.97 + 0.006) {
    return null;
  }

  if (glacier('gap', mapX, mapY) < 40 || lake('gap', mapX, mapY) < 14) {
    return null;
  }

  const isFrosted = random() < 0.24 + smooth(90, 300, height) * 0.5;

  return {
    species: isFrosted ? SPECIES.frosted : SPECIES.pine,
    shape: 'cone',
    radius: between(random, 1.15, 1.75),
    tall: between(random, 17, 30),
  };
}
