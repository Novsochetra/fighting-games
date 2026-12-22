import { GRID, TILE } from '../../../config.js';
import { LAND } from '../../../art/worlds/angkor.js';
import { smooth } from '../../../lib/scalar.js';
import { fractal } from '../../noise.js';
import { fallNear } from './falls.js';
import { pick } from './fields.js';
import { gapTo, inside, sitesNear } from './places.js';
import { riverGap } from './rivers.js';
import { inBasin } from './sites.js';

function crowdAt(x, deep, out) {
  const site = sitesNear(x, deep).find((near) => inside(near, near.outer, x, deep) > 0);
  if (!site) {
    return riverGap(x, deep) > 24 && !fallNear(x, deep) ? 0.34 : -1;
  }

  if (inBasin(site, gapTo(x, site.x), gapTo(deep, site.z))) {
    return 0.16;
  }

  return 0.1 - smooth(8, 60, out) * 0.34;
}

export function floating({ mapX, mapY, shore }) {
  const out = -shore;
  if (out < 5 || out > 170) {
    return null;
  }

  const patch = fractal(mapX, mapY, { period: 64, octaves: 3, salt: 713 });
  if (patch < -0.3) {
    return null;
  }

  const crowd = patch + crowdAt(mapX * TILE, mapY * TILE, out);
  const own = pick(mapX * GRID, mapY * GRID, 41);
  if (crowd < 0.22 || own > crowd * 2.4) {
    return null;
  }

  if (own < 0.07) {
    return LAND.lotus[own < 0.045 ? 0 : 1];
  }

  return LAND.pads[Math.floor(pick(mapX * GRID, mapY * GRID, 42) * 3)];
}
