import { TAU } from '../../../lib/scalar.js';
import { FLOORS, SECOND, SUMMIT } from '../../../models/props/temple-great.js';
import { CORNERS } from '../../../models/props/temple-gallery.js';
import { WALK_LONG } from '../../../models/props/temple-walk.js';
import { GREAT, SITES } from './plan.js';

const [{ ground, x: middle, outer, inner }] = SITES;
const { x: homeX, z: homeZ } = GREAT;
const WEST_GATE = 5610;
const EAST_GATE = 6696;
const DECK = ground + 2.6;

const towerAt = (model, x, deep, { y, size }) => ({ model, x, z: deep, y, size });

function towers() {
  const fourAt = (halfX, halfZ, look) =>
    CORNERS.map(([signX, signZ]) =>
      towerAt('prang', homeX + signX * halfX, homeZ + signZ * halfZ, look),
    );

  return [
    towerAt('prang', homeX, homeZ, { y: ground + FLOORS.crown, size: 116 }),
    ...fourAt(SUMMIT.half, SUMMIT.half, { y: ground + FLOORS.summit, size: 84 }),
    ...fourAt(SECOND.halfX, SECOND.halfZ, { y: ground + FLOORS.second, size: 64 }),
  ];
}

function gates() {
  const base = { model: 'westGate', x: WEST_GATE, z: homeZ, y: ground };
  const low = { model: 'gateHouse', y: ground, size: 1.5 };

  return [
    base,
    towerAt('prangSmall', WEST_GATE, homeZ, { y: ground + 12, size: 50 }),
    towerAt('prangSmall', WEST_GATE, homeZ - 52, { y: ground + 12, size: 42 }),
    towerAt('prangSmall', WEST_GATE, homeZ + 52, { y: ground + 12, size: 42 }),
    { ...low, x: EAST_GATE, z: homeZ },
    { ...low, x: homeX, z: homeZ + inner[1] - 36, turn: TAU / 4 },
    { ...low, x: homeX, z: homeZ - inner[1] + 36, turn: TAU / 4 },
  ];
}

const nagasAt = (x, turn) =>
  [-9, 9].map((aside) => ({ model: 'naga', x, z: homeZ + aside, y: DECK, turn }));

function walkFrom(from, upto) {
  const count = Math.round((upto - from) / WALK_LONG);
  const size = (upto - from) / count / WALK_LONG;

  return Array.from({ length: count }, (_, i) => ({
    model: 'walk',
    x: from + (i + 0.5) * WALK_LONG * size,
    z: homeZ,
    y: DECK,
    size,
  }));
}

function walks() {
  const bankWest = middle - outer[0] - 14;
  const bankEast = middle + outer[0] + 14;
  const terrace = homeX - 266;

  return [
    ...walkFrom(bankWest, WEST_GATE - 20),
    ...walkFrom(WEST_GATE + 20, terrace),
    ...walkFrom(EAST_GATE + 14, bankEast),
    ...nagasAt(bankWest - 3, TAU / 2),
    ...nagasAt(terrace + 4, 0),
    ...nagasAt(WEST_GATE + 22, TAU / 2),
    ...nagasAt(bankEast + 3, 0),
    ...[0.3, 0.68].map((share) => ({
      model: 'landing',
      x: WEST_GATE + 20 + (terrace - WEST_GATE - 20) * share,
      z: homeZ,
      y: DECK,
    })),
  ];
}

const libraries = () =>
  [-62, 62].map((aside) => ({
    model: 'gateHouse',
    x: homeX - 452,
    z: homeZ + aside,
    y: ground,
    size: 1.2,
  }));

export const greatTemple = () => [
  { model: 'greatGallery', x: homeX, z: homeZ, y: ground },
  { model: 'greatCourt', x: homeX, z: homeZ, y: ground },
  { model: 'greatHeart', x: homeX, z: homeZ, y: ground },
  ...towers(),
  ...gates(),
  ...walks(),
  ...libraries(),
];
