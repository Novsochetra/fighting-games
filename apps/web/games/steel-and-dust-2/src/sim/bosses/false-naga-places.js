import { surfaceAt } from '../../data/missions/floods.js';
import { screenEdges } from '../fighters/arena-bounds.js';
import { groundAt } from '../stage/terrain.js';

// offsets from the screen's left wall, tied to data/missions/specs/25-neak-pean-island.js: it rises over
// the mouths of the paving's arches, and its leap's left end clears the tree whose roots lie over the pool
export const PLACES = { left: 58, middle: 137, right: 218 };
const LEAP_ENDS = [118, 232];
const PAVING = [8, 200];
// the water seen from the paving: through the far mouths of its two vaults, and the open pool
const WATERS = [
  [27, 85],
  [107, 165],
  [200, 264],
];
// in the open pool nothing hides it, so it stands lower, with the water over its coil
const OPEN_WATER = 10;
const BEHIND_PAVING = 14;
const CHEST = 98;
const SIDES = 200;

export const across = (game, offset) => screenEdges(game).left + offset;

export function pavingOf(game) {
  const [left, right] = PAVING.map((offset) => across(game, offset));

  return { left, right, row: groundAt(game.terrain, left + 4) };
}

export const watersOf = (game) =>
  WATERS.map(([left, right]) => ({ left: across(game, left), right: across(game, right) }));

export const isInOpenPool = (game, x) => x > pavingOf(game).right;

export function rowAt(game, x) {
  const { row } = pavingOf(game);

  return isInOpenPool(game, x) ? row + OPEN_WATER : row;
}

const surfaceOf = (game, x) => (game.terrain.floods ? surfaceAt(game.terrain, x) : null);

// behind the paving the pool is seen from over it, so it lies higher on the screen than the water
// before the arches
export function waterAtIt(game, x) {
  const { right, row } = pavingOf(game);

  return (x > right ? surfaceOf(game, x) : null) ?? row + BEHIND_PAVING;
}

// the lake's own line before the stones, one row all along the screen: its shape swims under it
export const lakeLine = (game) => surfaceOf(game, pavingOf(game).left) ?? waterAtIt(game, 0);

// the lines of the lake along the screen, each from where to where: the open pool's stands higher
export function waterLines(game) {
  const { left, right } = pavingOf(game);
  const pool = watersOf(game)[2];
  const lineAt = (x) => Math.round(surfaceOf(game, x) ?? waterAtIt(game, x));

  return [
    { from: left - SIDES, to: right, line: lineAt(left) },
    { from: right, to: pool.right, line: lineAt((right + pool.right) / 2) },
    { from: pool.right, to: pool.right + SIDES, line: lineAt(left) },
  ];
}

export const waterOverIt = (game, x) => surfaceOf(game, x) ?? waterAtIt(game, x);

// where the freed water sets down the chest: on the paving, clear of it at its left place and its middle
export const chestSpot = (game) => ({ x: across(game, CHEST), y: pavingOf(game).row });

const nearest = (spots, x) =>
  spots.reduce((best, spot) => (Math.abs(spot - x) < Math.abs(best - x) ? spot : best));

const BEHIND_STONES = [PLACES.left, PLACES.middle];
const placesOf = (game, isHidden = false) =>
  (isHidden ? BEHIND_STONES : Object.values(PLACES)).map((offset) => across(game, offset));

export const middleOf = (game) => across(game, PLACES.middle);

export function nextPlace(game, boss, heroX, isHidden) {
  const others = placesOf(game, isHidden).filter((x) => Math.abs(x - boss.x) > 24);

  return nearest(others, heroX);
}

export const closePlace = (game, heroX, isHidden) => nearest(placesOf(game, isHidden), heroX);

const leapEnds = (game) => LEAP_ENDS.map((offset) => across(game, offset));

export const leapEndNear = (game, x) => nearest(leapEnds(game), x);

export const otherLeapEnd = (game, x) => leapEnds(game).find((end) => end !== leapEndNear(game, x));
