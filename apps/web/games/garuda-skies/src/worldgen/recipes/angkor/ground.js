import { TILE } from '../../../config.js';
import { LAND } from '../../../art/worlds/angkor.js';
import { smooth } from '../../../lib/scalar.js';
import { fractal, noise } from '../../noise.js';
import { blend, crownColor } from '../tint.js';
import { fallNear, isWetRock } from './falls.js';
import { isField, paddyAt, ripeness } from './fields.js';
import { roadGap, sitesNear, villageAt } from './places.js';
import { SPECIES } from './plants.js';
import { siteColor } from './stones.js';

const { crowns, rice } = LAND;
const CROWN_RAMPS = {
  [SPECIES.jungle]: [crowns.jungle, 27],
  [SPECIES.broad]: [crowns.broad, 22],
  [SPECIES.golden]: [crowns.golden, 20],
  [SPECIES.flame]: [crowns.flame, 16],
  [SPECIES.bloom]: [crowns.bloom, 13],
  [SPECIES.giant]: [crowns.jungle, 42],
  [SPECIES.garden]: [crowns.broad, 14],
};

const speckleAt = (mapX, mapY) => noise(mapX * 512, mapY * 512, 512, 3);

function meadowColor(mapX, mapY, speckle) {
  const patch = fractal(mapX, mapY, { period: 30, octaves: 3, salt: 211 }) + speckle * 0.16;

  return patch > 0
    ? blend(LAND.meadow, LAND.meadowPale, smooth(0, 0.3, patch))
    : blend(LAND.meadow, LAND.meadowDeep, smooth(0, 0.3, -patch));
}

function rockColor({ mapX, mapY, height, slope }, speckle) {
  const strata = noise(mapX * 90, mapY * 90 + height / 21, 256, 9) * 0.9 + speckle * 0.5;
  const rock =
    strata > 0
      ? blend(LAND.rock, LAND.rockPale, Math.min(1, strata * 1.4))
      : blend(LAND.rock, LAND.rockDark, Math.min(1, -strata * 1.6));

  return blend(LAND.moss, rock, smooth(0.6, 0.95, slope + speckle * 0.2));
}

function openGround(spot) {
  const speckle = speckleAt(spot.mapX, spot.mapY);
  if (spot.shore < 9 + speckle * 8) {
    return spot.shore < 5 ? LAND.mudWet : LAND.mud;
  }

  const bare = smooth(0.5, 0.85, spot.slope + speckle * 0.2);
  const meadow = meadowColor(spot.mapX, spot.mapY, speckle);

  return bare > 0.02 ? blend(meadow, rockColor(spot, speckle), bare) : meadow;
}

function roadColor(gap, speckle) {
  const rut = Math.abs(gap + 4.5) < 2 ? 0.28 : 0;

  return blend(LAND.earth, speckle > 0 ? LAND.earthPale : LAND.earthDeep, Math.abs(speckle) + rut);
}

function riceColor(own, ripe) {
  if (own < 0.17) {
    return rice.wet[own < 0.08 ? 0 : 1];
  }

  const shifted = ((own - 0.17) / 0.83) * 0.68 + (ripe - 0.24) * 0.5;
  const tones = rice.dry;
  const place = Math.floor(Math.min(0.999, Math.max(0, shifted)) * tones.length);

  return tones[place];
}

function fieldColor({ mapX, mapY }) {
  const { own, bund } = paddyAt(mapX, mapY);
  const speckle = speckleAt(mapX, mapY);
  if (bund < 4.4) {
    return speckle > 0.1 ? LAND.bundPale : LAND.bund;
  }

  const color = riceColor(own, ripeness(mapX, mapY));

  return own < 0.17 ? color : blend(color, LAND.meadowDeep, Math.max(0, speckle) * 0.34);
}

function yardColor({ mapX, mapY }, yard) {
  const speckle = speckleAt(mapX, mapY);
  const garden = fractal(mapX, mapY, { period: 150, octaves: 2, salt: 61 });

  return garden + 0.1 > yard * 0.4
    ? blend(LAND.lawn, LAND.lawnDeep, Math.max(0, garden + speckle))
    : blend(LAND.bundPale, LAND.earthPale, Math.max(0, speckle) + 0.2);
}

export function land(spot) {
  const { mapX, mapY, kind, tone } = spot;
  if (kind) {
    const [ramp, tall] = CROWN_RAMPS[kind];

    return crownColor(ramp, { crown: spot.crown, tone }, tall);
  }

  const x = mapX * TILE;
  const deep = mapY * TILE;
  const stones = siteColor(sitesNear(x, deep), spot, x, deep);
  if (stones) {
    return stones;
  }

  const fall = fallNear(x, deep);
  if (fall && isWetRock(fall)) {
    return LAND.stream;
  }

  const gap = roadGap(x, deep);
  if (gap < 0) {
    return roadColor(gap, speckleAt(mapX, mapY));
  }

  const yard = villageAt(x, deep);
  if (yard > 0 && spot.shore > 8) {
    return yardColor(spot, yard);
  }

  return spot.shore > 10 && isField(mapX, mapY) ? fieldColor(spot) : openGround(spot);
}
