import { groundAt } from '../../../../src/sim/stage/terrain.js';

const HANGS = new Set(['hang', 'sky']);

const isOver = (x, { from, to }) => x >= from && x < to;

const surfacesOf = ({ terrain, zone }, x) => [
  groundAt(terrain, x),
  ...terrain.platforms.filter((deck) => x >= deck.x && x <= deck.x + deck.width).map(({ y }) => y),
  ...(zone.tiles?.blocks ?? []).filter((block) => isOver(x, block)).map(({ top }) => top),
];

const isOnWall = ({ zone }, x, row) =>
  (zone.tiles?.backs ?? []).some(
    (back) => isOver(x, back) && row >= back.top && row <= back.bottom,
  );

const isInWater = ({ water }, x, row) =>
  water.some((pool) => x >= pool.x && x < pool.x + pool.width && row >= pool.y);

// where the road has nothing at a lifted piece's own row, the specs do not say what holds it
function raisedOn(road, x, row) {
  if (surfacesOf(road, x).includes(row)) {
    return 'ground';
  }

  if (isInWater(road, x, row)) {
    return 'water';
  }

  return isOnWall(road, x, row) ? 'wall' : null;
}

function dressStands(dress, road, art) {
  if (art.hover) {
    return 'air';
  }

  if (HANGS.has(dress.on)) {
    return dress.raise ? null : 'hangs';
  }

  if (!dress.raise) {
    // a pier's own bed may lie under the screen, where the scan shows no ground
    return isInWater(road, dress.x, groundAt(road.terrain, dress.x)) ? 'water' : 'ground';
  }

  return dress.on === 'ground'
    ? raisedOn(road, dress.x, groundAt(road.terrain, dress.x) - dress.raise)
    : null;
}

function deckStands({ kind, afloat, hung, floats }, sprites) {
  if (floats !== undefined) {
    return 'water';
  }

  if (hung) {
    return 'hangs';
  }

  return sprites[kind]?.legs && !afloat ? 'ground' : null;
}

export const standsOf = { dress: dressStands, deck: deckStands };
