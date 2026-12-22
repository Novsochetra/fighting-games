import { LAND } from '../../../art/worlds/angkor.js';
import { smooth } from '../../../lib/scalar.js';
import { fractal, noise } from '../../noise.js';
import { blend } from '../tint.js';
import { massAt } from './masses.js';
import { gapTo, inside } from './places.js';
import { onWall } from './sites.js';

const { sandstone } = LAND;

const sandstoneAt = (tall, speckle) => {
  const band = Math.floor(tall / 9) % 2 ? 0 : 0.35;

  return speckle + band > 0.2
    ? blend(sandstone[1], sandstone[2], Math.min(1, speckle + band))
    : blend(sandstone[1], sandstone[0], Math.min(1, 0.3 - speckle));
};

function courtColor(spot, tall, speckle) {
  if (spot.slope > 0.3) {
    return sandstoneAt(tall, speckle);
  }

  const sunk = fractal(spot.mapX, spot.mapY, { period: 170, octaves: 2, salt: 53 });

  return sunk > 0.04
    ? blend(LAND.lawn, LAND.lawnDeep, Math.max(0, speckle))
    : blend(LAND.paving[1], LAND.paving[0], Math.max(0, 0.3 + speckle * 0.6));
}

function lawnColor({ mapX, mapY }, speckle, worn) {
  const patch = fractal(mapX, mapY, { period: 60, octaves: 2, salt: 97 }) + speckle * 0.2;
  const lawn =
    patch > 0
      ? blend(LAND.lawn, LAND.lawnPale, smooth(0, 0.34, patch))
      : blend(LAND.lawn, LAND.lawnDeep, smooth(0, 0.34, -patch));

  return worn > 0 ? blend(lawn, LAND.earth, worn) : lawn;
}

function wornAt(site, x, deep) {
  const temple = site.kind === 'great' ? 96 : 0;
  const axis = Math.min(Math.abs(deep), Math.abs(x - temple));
  if (axis < 9) {
    return 0.9;
  }

  const depth = Math.min(site.inner[0] - Math.abs(x), site.inner[1] - Math.abs(deep));

  return Math.abs(depth - 66) < 5 ? 0.75 : 0;
}

function islandColor(site, spot, x, deep) {
  const { mapX, mapY, shore } = spot;
  const speckle = noise(mapX * 512, mapY * 512, 512, 3);
  const left = gapTo(x, site.x);
  const far = gapTo(deep, site.z);
  const tall = massAt(site.kind, left, far);
  if (shore < 8 || tall > 0) {
    return shore < 8 ? LAND.bank : courtColor(spot, tall, speckle);
  }

  if (onWall(site, left, far)) {
    return speckle > 0 ? LAND.laterite : LAND.lateriteDeep;
  }

  return lawnColor(spot, speckle, wornAt(site, left, far));
}

export function siteColor(sites, spot, x, deep) {
  for (const site of sites) {
    const edge = inside(site, site.outer, x, deep);
    if (edge >= 0) {
      return islandColor(site, spot, x, deep);
    }

    if (edge > -9 && spot.shore < 9) {
      return LAND.bank;
    }

    if (edge > -22 && site.outer[0] !== site.inner[0]) {
      return edge > -14 ? LAND.lawnDeep : LAND.earth;
    }
  }

  return null;
}
