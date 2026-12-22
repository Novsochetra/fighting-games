import { TAU } from '../../../lib/scalar.js';
import { FACES } from '../../../models/props/temple-faces.js';
import { HIGH_PYRAMID, PYRAMID } from '../../../models/props/temple-pyramid.js';
import { WALK_LONG } from '../../../models/props/temple-walk.js';
import { SITES } from './plan.js';

const FOUR = [
  [1, 1],
  [-1, 1],
  [-1, -1],
  [1, -1],
];

const towerOn =
  ({ x, z, ground }, model) =>
  (left, far, rise, size) => ({ model, x: x + left, z: z + far, y: ground + rise, size });

function facesTemple(site) {
  const tower = towerOn(site, 'faceTower');
  const { floor, second, third } = FACES;
  const ringOf = (count, reach, rise, size) =>
    Array.from({ length: count }, (_, i) => {
      const angle = ((i + 0.5) / count) * TAU;

      return tower(
        Math.cos(angle) * reach,
        Math.sin(angle) * reach * 0.94,
        rise,
        size - (i % 2) * 5,
      );
    });

  return [
    { model: 'facesBase', x: site.x, z: site.z, y: site.ground },
    tower(0, 0, third - 3, 62),
    ...ringOf(6, 27, third - 5, 40),
    ...ringOf(10, 50, second - 3, 38),
    ...FOUR.map(([signX, signZ]) => tower(signX * 90, signZ * 78, floor - 1, 34)),
    ...FOUR.map(([signX, signZ], i) =>
      tower(i % 2 ? signX * 90 : 0, i % 2 ? 0 : signZ * 78, floor, 32),
    ),
  ];
}

function pyramidTemple(site) {
  const tower = towerOn(site, 'prangSmall');
  const { x, z, ground } = site;
  const reach = PYRAMID.topHalf * 0.64;

  return [
    { model: 'pyramid', x, z, y: ground },
    tower(0, 0, PYRAMID.tall, 44),
    ...FOUR.map(([signX, signZ]) => tower(signX * reach, signZ * reach, PYRAMID.tall, 28)),
    ...FOUR.map(([signX, signZ]) => tower(signX * 72, signZ * 72, -1, 26)),
  ];
}

const highPyramid = (site) => [
  { model: 'pyramidHigh', x: site.x, z: site.z, y: site.ground },
  towerOn(site, 'prangSmall')(0, 0, HIGH_PYRAMID.tall, 44),
  ...[-1, 1].map((side) => towerOn(site, 'prangSmall')(side * 100, 0, -1, 30)),
];

const trioTemple = (site) => [
  { model: 'trioBase', x: site.x, z: site.z, y: site.ground },
  towerOn(site, 'prangSmall')(-12, 0, 6, 40),
  towerOn(site, 'prangSmall')(-12, 24, 6, 32),
  towerOn(site, 'prangSmall')(-12, -24, 6, 32),
  { model: 'gateHouse', x: site.x + 80, z: site.z, y: site.ground },
  { model: 'gateHouse', x: site.x - 80, z: site.z, y: site.ground, size: 0.9 },
];

function jungleTemple(site, random) {
  const ruin = towerOn(site, 'ruin');
  const { x, z, ground } = site;
  const figs = [
    [-72, 24],
    [36, 60],
    [72, -30],
    [-24, -60],
    [14, 6],
  ];

  return [
    ruin(0, 0, 0, 44),
    ...FOUR.map(([signX, signZ]) => ruin(signX * 40, signZ * 34, 0, 26 + random() * 8)),
    ...[-1, 1].map((side) => ({ model: 'gateHouse', x: x + side * 72, z, y: ground, size: 1.1 })),
    ...figs.map(([left, far]) => ({
      model: 'fig',
      x: x + left,
      z: z + far,
      y: ground + 3,
      turn: random() * TAU,
      size: 0.8 + random() * 0.4,
    })),
  ];
}

const loneRuin = (site, random) => [
  towerOn(site, 'ruin')(0, 0, 0, 40),
  {
    model: 'fig',
    x: site.x - 22,
    z: site.z + 14,
    y: site.ground - 1,
    turn: random() * TAU,
    size: 0.8,
  },
];

const lakeTemple = (site) => [
  { model: 'trioBase', x: site.x, z: site.z, y: site.ground, size: 0.8 },
  towerOn(site, 'prangSmall')(-8, 0, 4, 42),
  ...FOUR.map(([signX, signZ]) => towerOn(site, 'prangSmall')(signX * 34, signZ * 32, 0, 24)),
];

const BUILDERS = {
  great: () => [],
  faces: facesTemple,
  pyramid: pyramidTemple,
  pyramidHigh: highPyramid,
  trio: trioTemple,
  jungle: jungleTemple,
  ruin: loneRuin,
  lake: lakeTemple,
};

const SIDES = {
  west: { left: -1, far: 0, axis: 0, turn: 0 },
  east: { left: 1, far: 0, axis: 0, turn: 0 },
  north: { left: 0, far: 1, axis: 1, turn: TAU / 4 },
  south: { left: 0, far: -1, axis: 1, turn: TAU / 4 },
};

function waysOf({ kind, x, z, ground, outer, inner, ways = [] }) {
  if (kind === 'great' || kind === 'ruin') {
    return [];
  }

  return ways.map((way) => {
    const { left, far, axis, turn } = SIDES[way];
    const reach = (outer[axis] + inner[axis]) / 2;
    const size = (outer[axis] - inner[axis] + 20) / WALK_LONG;

    return {
      model: 'walk',
      x: x + left * reach,
      z: z + far * reach,
      y: ground + 1,
      turn,
      size,
    };
  });
}

export const smallTemples = ({ random }) =>
  SITES.flatMap((site) => [...BUILDERS[site.kind](site, random), ...waysOf(site)]);
