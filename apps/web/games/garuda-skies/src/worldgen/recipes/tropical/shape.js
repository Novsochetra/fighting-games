import { mix, smooth } from '../../../lib/scalar.js';
import { fractal, ridges } from '../../noise.js';
import { islets } from '../islets.js';
import { createSpires } from '../spires.js';

const ISLETS = { cells: 15, salt: 300, chance: 0.42, wide: [0.006, 0.015], tall: [36, 120] };
const KEYS = { cells: 37, salt: 900, chance: 0.16, wide: [0.002, 0.0046], tall: [8, 26] };

const spires = createSpires({
  cells: 22,
  salt: 4100,
  chance: 0.44,
  wide: [0.0022, 0.0056],
  tall: [55, 190],
  zone: { period: 5, octaves: 2, salt: 63, above: 0.02 },
  rim: { period: 110, octaves: 2, reach: 0.0032 },
});

export function outline(mapX, mapY) {
  const x = mapX + fractal(mapX, mapY, { period: 4, octaves: 4, salt: 11 }) * 0.08;
  const y = mapY + fractal(mapX, mapY, { period: 4, octaves: 4, salt: 97 }) * 0.08;

  const basin = fractal(x, y, { period: 3, octaves: 5, salt: 29 });
  const lagoon = fractal(x, y, { period: 8, octaves: 4, salt: 171 });
  const range = fractal(x, y, { period: 3, octaves: 3, salt: 67 });
  const crest = ridges(x, y, { period: 7, octaves: 4, salt: 131 });
  const lowland = (basin - 0.05) * 350 + lagoon * 150;
  const massif = smooth(0.0, 0.3, range + basin * 0.55);
  const height = lowland + massif * (crest * 900 + 60) * smooth(-40, 60, lowland + massif * 40);

  const rim = { period: 60, octaves: 3 };
  const wobbleX = mapX + fractal(mapX, mapY, { ...rim, salt: 733 }) * 0.013;
  const wobbleY = mapY + fractal(mapX, mapY, { ...rim, salt: 757 }) * 0.013;
  const small = islets(wobbleX, wobbleY, { ...ISLETS, floor: -400 });

  return Math.max(height, small, islets(wobbleX, wobbleY, { ...KEYS, floor: -400 }));
}

export function inlandWater(mapX, mapY) {
  const bend = fractal(mapX, mapY, { period: 26, octaves: 2, salt: 433 }) * 0.05;
  const line = Math.abs(fractal(mapX, mapY, { period: 5, octaves: 2, salt: 401 }) + bend);
  const pond = fractal(mapX, mapY, { period: 19, octaves: 2, salt: 555 });
  const river = 1 - smooth(0.008, 0.024, line);
  const lake = smooth(0.33, 0.37, pond);

  return { wet: Math.max(river, lake), valley: 1 - smooth(0.02, 0.13, line) };
}

function rolled({ mapX, mapY, height }) {
  const rugged = smooth(90, 420, height);
  const rolling = fractal(mapX, mapY, { period: 28, octaves: 3, salt: 7 });
  const craggy = ridges(mapX, mapY, { period: 44, octaves: 3, salt: 201 }) - 0.35;
  const cliffs = smooth(0.02, 0.2, fractal(mapX, mapY, { period: 15, octaves: 2, salt: 611 }));
  const step = cliffs * smooth(4, 26, height) * (1 - rugged) * 46;
  const rough = height + rolling * mix(15, 34, rugged) + craggy * rugged * 96 + step;
  if (rough < 0) {
    return rough;
  }

  const { wet, valley } = inlandWater(mapX, mapY);
  const lowered = rough * (1 - valley * 0.72 * (1 - smooth(180, 460, rough)));

  return mix(lowered, -7, wet * (1 - smooth(60, 130, lowered)));
}

export const detail = (spot) => Math.max(rolled(spot), spires(spot.mapX, spot.mapY));

export function coast({ distance, height, mapX, mapY }) {
  const rocky = smooth(0.02, 0.14, fractal(mapX, mapY, { period: 15, octaves: 2, salt: 611 }));
  const beach = 0.4 + distance * mix(0.09, 1.4, rocky) + Math.max(0, distance - 34) * 0.9;
  const free = Math.max(0, distance - mix(120, 14, rocky)) * 8;

  const gentle = Math.min(Math.max(height, 0.3), beach + free);

  return Math.max(gentle, Math.min(height, spires(mapX, mapY)));
}

export function seabed({ distance, height }) {
  return -Math.min(60, 0.3 - distance * 0.05 + Math.max(0, -height - 6) * 0.45);
}
