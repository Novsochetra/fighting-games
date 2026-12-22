import { TILE } from '../../../config.js';
import { clamp } from '../../../lib/scalar.js';
import { FARMS, SITES, VILLAGES } from './plan.js';
import { ROADS } from './roads.js';

const SIDE = 64;
const SQUARE = TILE / SIDE;
const NONE = [];

export const gapTo = (from, upto) => {
  const gap = from - upto;

  return gap - TILE * Math.floor(gap / TILE + 0.5);
};

// Which things lie near each square of the map, so a spot asks only its own few neighbours.
function indexOf(items, boxOf) {
  const squares = new Map();

  for (const item of items) {
    const [low, high] = boxOf(item).map((corner) => corner.map((at) => Math.floor(at / SQUARE)));
    for (let row = low[1]; row <= high[1]; row++) {
      for (let column = low[0]; column <= high[0]; column++) {
        const key = (row & (SIDE - 1)) * SIDE + (column & (SIDE - 1));
        squares.set(key, [...(squares.get(key) ?? NONE), item]);
      }
    }
  }

  const lists = Array.from({ length: SIDE * SIDE }, (_, key) => squares.get(key) ?? NONE);

  return (x, deep) =>
    lists[(Math.floor(deep / SQUARE) & (SIDE - 1)) * SIDE + (Math.floor(x / SQUARE) & (SIDE - 1))];
}

const around = (x, deep, reachX, reachZ) => [
  [x - reachX, deep - reachZ],
  [x + reachX, deep + reachZ],
];

export const SKIRT = 90;
export const sitesNear = indexOf(SITES, ({ x, z, outer, skirt = SKIRT }) =>
  around(x, z, outer[0] + skirt + 30, outer[1] + skirt + 30),
);

const ROAD_REACH = 70;
const roadsNear = indexOf(ROADS, ({ from, upto }) => [
  [Math.min(from[0], upto[0]) - ROAD_REACH, Math.min(from[1], upto[1]) - ROAD_REACH],
  [Math.max(from[0], upto[0]) + ROAD_REACH, Math.max(from[1], upto[1]) + ROAD_REACH],
]);

const farmsNear = indexOf(FARMS, ({ x, z, reach }) => around(x, z, reach, reach));

function gapToRoad({ from, upto, wide }, x, deep) {
  const longX = upto[0] - from[0];
  const longZ = upto[1] - from[1];
  const share =
    ((x - from[0]) * longX + (deep - from[1]) * longZ) / (longX * longX + longZ * longZ);
  const along = clamp(share, 0, 1);
  const gapX = x - from[0] - longX * along;
  const gapZ = deep - from[1] - longZ * along;

  return Math.sqrt(gapX * gapX + gapZ * gapZ) - wide;
}

// Metres to the edge of the nearest road, below zero on it; roads far off all count as far.
export function roadGap(x, deep) {
  let nearest = ROAD_REACH;
  for (const road of roadsNear(x, deep)) {
    nearest = Math.min(nearest, gapToRoad(road, x, deep));
  }

  return nearest;
}

const VILLAGE_REACH = 170;
const villagesNear = indexOf(VILLAGES, ({ x, z }) => around(x, z, VILLAGE_REACH, VILLAGE_REACH));

export function villageAt(x, deep) {
  const [village] = villagesNear(x, deep);
  if (!village) {
    return 0;
  }

  const gapX = gapTo(x, village.x) / VILLAGE_REACH;
  const gapZ = gapTo(deep, village.z) / VILLAGE_REACH;

  return Math.max(0, 1 - gapX * gapX - gapZ * gapZ);
}

// How surely a spot is farmland, 0 to 1, before the noise frays its edges.
export function farmland(x, deep) {
  let most = 0;
  for (const farm of farmsNear(x, deep)) {
    const gapX = gapTo(x, farm.x) / farm.reach;
    const gapZ = gapTo(deep, farm.z) / farm.reach;
    most = Math.max(most, (1 - gapX * gapX - gapZ * gapZ) * farm.sure);
  }

  return most;
}

export const inside = ({ x, z }, half, spotX, spotZ) =>
  Math.min(half[0] - Math.abs(gapTo(spotX, x)), half[1] - Math.abs(gapTo(spotZ, z)));
