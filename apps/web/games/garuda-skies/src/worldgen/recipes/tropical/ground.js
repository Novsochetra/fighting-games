import { LAND } from '../../../art/worlds/tropical.js';
import { smooth } from '../../../lib/scalar.js';
import { fractal, noise } from '../../noise.js';
import { blend, crownColor } from '../tint.js';
import { SPECIES } from './plants.js';
import { inlandWater } from './shape.js';

const REEF_STEPS = [-0.16, 0.06, 0.3];

const { crowns, flowers, reef } = LAND;
const CROWN_RAMPS = {
  [SPECIES.jungle]: [crowns.jungle, 27],
  [SPECIES.broad]: [crowns.broad, 21],
  [SPECIES.palm]: [crowns.palm, 17],
  [SPECIES.flame]: [crowns.flame, 16],
  [SPECIES.bloom]: [crowns.bloom, 13],
};

function meadowColor(mapX, mapY, speckle) {
  const garden = fractal(mapX, mapY, { period: 34, octaves: 2, salt: 317 });
  if (garden > 0.2 && speckle > 0.26) {
    return flowers[Math.floor((garden * 61 + mapX * 170 + mapY * 90) % flowers.length)];
  }

  const patch = fractal(mapX, mapY, { period: 18, octaves: 3, salt: 211 });

  return patch > 0
    ? blend(LAND.meadow, LAND.meadowPale, smooth(0, 0.22, patch + speckle * 0.08))
    : blend(LAND.meadow, LAND.meadowDeep, smooth(0, 0.26, speckle * 0.08 - patch));
}

function rockColor({ mapX, mapY, height, slope }, speckle) {
  const strata = noise(mapX * 90, mapY * 90 + height / 26, 256, 9) * 0.8 + speckle * 0.6;
  const rock =
    strata > 0
      ? blend(LAND.rock, LAND.rockPale, strata * 1.2)
      : blend(LAND.rock, LAND.rockDark, Math.min(1, -strata * 1.6));

  return blend(LAND.moss, rock, smooth(0.62, 0.9, slope + speckle * 0.2));
}

function openGround(spot) {
  const { mapX, mapY, height, slope } = spot;
  const speckle = noise(mapX * 512, mapY * 512, 512, 3);
  const bare = smooth(0.55, 0.85, slope + speckle * 0.2 + smooth(500, 900, height) * 0.4);

  return bare > 0.02
    ? blend(meadowColor(mapX, mapY, speckle), rockColor(spot, speckle), bare)
    : meadowColor(mapX, mapY, speckle);
}

function beachColor(ragged, { mapX, mapY }) {
  if (inlandWater(mapX, mapY).valley > 0.55) {
    return ragged < 9 ? LAND.mud : null;
  }

  if (ragged < 8) {
    return LAND.wetSand;
  }

  return ragged < 30 ? blend(LAND.sandPale, LAND.sand, smooth(8, 26, ragged)) : null;
}

export function land(spot) {
  const { kind, shore, height, slope, mapX, mapY } = spot;
  if (kind) {
    const [ramp, tall] = CROWN_RAMPS[kind];

    return crownColor(ramp, spot, tall);
  }

  const ragged = shore + noise(mapX * 128, mapY * 128, 128, 19) * 13;
  const beach = height < 9 && slope < 0.7 && ragged < 30 ? beachColor(ragged, spot) : null;

  return beach ?? openGround(spot);
}

export function floating({ mapX, mapY, shore }) {
  const out = -shore;
  if (out < 26 || out > 420) {
    return null;
  }

  const lace = fractal(mapX, mapY, { period: 110, octaves: 3, salt: 713 });
  const bend = fractal(mapX, mapY, { period: 20, octaves: 2, salt: 727 });
  const gap = smooth(-0.02, 0.2, fractal(mapX, mapY, { period: 9, octaves: 2, salt: 739 }));
  const ring = (1 - Math.abs(out - 240 - bend * 200) / 58) * (0.35 + gap * 0.65);
  const heads = smooth(0.3, 0.42, lace) * (1 - smooth(150, 230, out)) * 0.8;
  const coral = Math.max(ring + lace * 1.7 - 0.36, heads);
  if (coral < 0.36) {
    return null;
  }

  if (coral < 0.46) {
    return LAND.shoal;
  }

  const pick = noise(mapX * 300, mapY * 300, 300, 41) + lace * 0.6;
  let shade = 0;
  while (pick > REEF_STEPS[shade]) {
    shade += 1;
  }

  return reef[shade];
}
