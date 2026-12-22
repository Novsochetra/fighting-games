import { mix, smooth } from '../../../lib/scalar.js';
import { massAt } from './masses.js';
import { SKIRT, gapTo, inside } from './places.js';

const MOAT = -7;
const WAY_HALF = 7;

const WAYS = {
  west: (x, deep) => (x < 0 ? Math.abs(deep) : Infinity),
  east: (x, deep) => (x > 0 ? Math.abs(deep) : Infinity),
  north: (x, deep) => (deep > 0 ? Math.abs(x) : Infinity),
  south: (x, deep) => (deep < 0 ? Math.abs(x) : Infinity),
};

// Basins cut into a site's own lawn: x, z, half width x, half width z, from its middle.
export const BASINS = {
  great: [
    [-258, 84, 54, 30],
    [-258, -84, 54, 30],
  ],
  faces: [
    [168, 126, 36, 42],
    [168, -126, 36, 42],
    [-168, 0, 24, 60],
  ],
  trio: [],
  jungle: [[114, 0, 18, 60]],
  pyramid: [],
  pyramidHigh: [[-114, 0, 24, 66]],
  ruin: [],
  lake: [],
};

// The line of a site's outer wall: metres in from the bank of its island, and how high.
export const WALLS = { great: [36, 7], faces: [18, 8], jungle: [18, 6], pyramidHigh: [18, 6] };
const GATE_HALF = 13;

const onWay = ({ ways = [] }, x, deep) => ways.some((way) => WAYS[way](x, deep) < WAY_HALF);

export const inBasin = ({ kind }, x, deep) =>
  BASINS[kind].some(
    ([middleX, middleZ, halfX, halfZ]) =>
      Math.abs(x - middleX) < halfX && Math.abs(deep - middleZ) < halfZ,
  );

export function onWall({ kind, inner }, x, deep) {
  const wall = WALLS[kind];
  if (!wall || Math.abs(x) < GATE_HALF || Math.abs(deep) < GATE_HALF) {
    return false;
  }

  const depth = Math.min(inner[0] - Math.abs(x), inner[1] - Math.abs(deep));

  return Math.abs(depth - wall[0]) < 3;
}

function islandHeight(site, x, deep) {
  if (inBasin(site, x, deep)) {
    return MOAT;
  }

  const wall = onWall(site, x, deep) ? WALLS[site.kind][1] : 0;

  return site.ground + Math.max(wall, massAt(site.kind, x, deep));
}

const bankOf = ({ ground, dike = 0 }, edge) =>
  ground + dike * smooth(-54, -30, edge) * (1 - smooth(-14, -6, edge));

export function shapeSite(site, spotX, spotZ, natural) {
  const edge = inside(site, site.outer, spotX, spotZ);
  const { skirt = SKIRT } = site;
  if (edge < 0) {
    return edge < -skirt
      ? natural
      : mix(natural, bankOf(site, edge), smooth(-skirt, -skirt * 0.25, edge));
  }

  const x = gapTo(spotX, site.x);
  const deep = gapTo(spotZ, site.z);
  if (inside(site, site.inner, spotX, spotZ) < 0) {
    return onWay(site, x, deep) ? site.ground - 1 : MOAT;
  }

  return islandHeight(site, x, deep);
}
