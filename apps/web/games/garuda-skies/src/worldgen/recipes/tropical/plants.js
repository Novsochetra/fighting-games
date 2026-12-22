import { smooth } from '../../../lib/scalar.js';
import { fractal } from '../../noise.js';

export const SPECIES = { bare: 0, jungle: 1, broad: 2, palm: 3, flame: 4, bloom: 5 };

const between = (random, [low, high]) => low + random() * (high - low);

const CROWNS = {
  [SPECIES.jungle]: { radius: [2.1, 3.9], tall: [17, 29], shape: 'dome' },
  [SPECIES.broad]: { radius: [1.9, 3.3], tall: [12, 21], shape: 'dome' },
  [SPECIES.palm]: { radius: [1.3, 1.9], tall: [12, 18], shape: 'flat' },
  [SPECIES.flame]: { radius: [1.8, 2.6], tall: [11, 16], shape: 'dome' },
  [SPECIES.bloom]: { radius: [1.5, 2.3], tall: [8, 13], shape: 'dome' },
};

function speciesAt({ mapX, mapY, height, shore, random }) {
  if (shore < 72 && height < 30) {
    return random() < 0.86 ? SPECIES.palm : SPECIES.broad;
  }

  const patch = fractal(mapX, mapY, { period: 23, octaves: 2, salt: 77 });
  const rare = random();
  if (rare < 0.022 + Math.max(0, patch - 0.2) * 0.4) {
    return patch > 0.05 ? SPECIES.flame : SPECIES.bloom;
  }

  return patch + (random() - 0.5) * 0.5 > 0.02 ? SPECIES.broad : SPECIES.jungle;
}

export function tree(spot) {
  const { mapX, mapY, height, shore, slope, random } = spot;
  if (height < 1.6 || shore < 25 || slope > 1.5) {
    return null;
  }

  const wood = fractal(mapX, mapY, { period: 10, octaves: 4, salt: 191, gain: 0.55 });
  const dense = smooth(-0.14, 0.02, wood - slope * 0.1 + smooth(60, 200, height) * 0.16);
  const chance = dense * (1 - smooth(620, 820, height) * 0.8);
  if (random() > chance * 0.96 + 0.02) {
    return null;
  }

  const species = speciesAt(spot);
  const { radius, tall, shape } = CROWNS[species];

  return { species, shape, radius: between(random, radius), tall: between(random, tall) };
}
