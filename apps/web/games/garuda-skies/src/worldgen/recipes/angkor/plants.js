import { TILE } from '../../../config.js';
import { smooth } from '../../../lib/scalar.js';
import { fractal } from '../../noise.js';
import { fallNear, isWetRock } from './falls.js';
import { isField } from './fields.js';
import { massAt } from './masses.js';
import { gapTo, inside, roadGap, sitesNear, villageAt } from './places.js';
import { WALLS } from './sites.js';

export const SPECIES = {
  bare: 0,
  jungle: 1,
  broad: 2,
  golden: 3,
  flame: 4,
  bloom: 5,
  giant: 6,
  garden: 7,
};

const between = (random, [low, high]) => low + random() * (high - low);

const CROWNS = {
  [SPECIES.jungle]: { radius: [2.3, 3.9], tall: [17, 29] },
  [SPECIES.broad]: { radius: [2, 3.3], tall: [13, 23] },
  [SPECIES.golden]: { radius: [1.7, 2.9], tall: [12, 21] },
  [SPECIES.flame]: { radius: [1.8, 2.6], tall: [11, 17] },
  [SPECIES.bloom]: { radius: [1.5, 2.2], tall: [9, 14] },
  [SPECIES.giant]: { radius: [3.4, 4.8], tall: [34, 46] },
  [SPECIES.garden]: { radius: [1.3, 2], tall: [9, 14] },
};

const LAWN_TREES = { great: 0.07, faces: 0.22, jungle: 0.72, ruin: 0.7, lake: 0 };

function lawnChance(site, x, deep) {
  const depth = inside(site, site.inner, x, deep);
  const left = gapTo(x, site.x);
  const far = gapTo(deep, site.z);
  if (depth < 10 || massAt(site.kind, left, far) > 0) {
    return 0;
  }

  const isAxis = Math.abs(left) < 34 || Math.abs(far) < 34;
  const wall = WALLS[site.kind];
  const isAtWall = wall && Math.abs(depth - wall[0]) < 14;

  return isAxis || isAtWall ? 0 : (LAWN_TREES[site.kind] ?? 0.14);
}

function wildChance({ mapX, mapY, height, slope }, x, deep) {
  const fall = fallNear(x, deep);
  if (roadGap(x, deep) < 13 || (fall && isWetRock(fall))) {
    return 0;
  }

  if (villageAt(x, deep) > 0) {
    return 0.16;
  }

  if (isField(mapX, mapY)) {
    return 0.012;
  }

  const wood = fractal(mapX, mapY, { period: 13, octaves: 3, salt: 191 });

  return 0.25 + 0.72 * smooth(-0.3, -0.16, wood - slope * 0.08 + smooth(40, 120, height) * 0.1);
}

function speciesAt({ mapX, mapY, height, random }) {
  const patch = fractal(mapX, mapY, { period: 21, octaves: 2, salt: 77 });
  const rare = random();
  if (rare < 0.012) {
    return patch > 0 ? SPECIES.flame : SPECIES.bloom;
  }

  if (rare < 0.045 && height < 90) {
    return SPECIES.giant;
  }

  const mood = patch + (random() - 0.5) * 0.7;
  if (mood > 0.3) {
    return SPECIES.golden;
  }

  return mood > 0 ? SPECIES.broad : SPECIES.jungle;
}

const isGarden = (site, x, deep) =>
  site ? site.kind !== 'jungle' && site.kind !== 'ruin' : villageAt(x, deep) > 0;

export function tree(spot) {
  const { mapX, mapY, height, shore, slope, random } = spot;
  if (height < 3 || shore < 12 || slope > 1.6) {
    return null;
  }

  const x = mapX * TILE;
  const deep = mapY * TILE;
  const site = sitesNear(x, deep).find((near) => inside(near, near.outer, x, deep) > -20);
  if (random() > (site ? lawnChance(site, x, deep) : wildChance(spot, x, deep))) {
    return null;
  }

  const species = isGarden(site, x, deep) ? SPECIES.garden : speciesAt(spot);
  const { radius, tall } = CROWNS[species];

  return {
    species,
    shape: 'dome',
    radius: between(random, radius),
    tall: between(random, tall),
  };
}
