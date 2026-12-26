import { surfaceAt } from '../../data/missions/floods.js';
import { highestSurfaceAt } from '../../data/missions/terrain.js';
import { heroNear } from '../coop/heroes.js';
import { groundAt } from '../stage/terrain.js';
import { across, closePlace, isInOpenPool, pavingOf } from './false-naga-places.js';

// past the open pool the kerb before the gate lies lower than the paving; a hero who has fled to it, or
// stands on the last step in the water before it, is fought there as he is on the paving
const BANK = [264, 384];
const STEP = 240;
// where its neck and its blades reach well over the bank's edge
const BESIDE_BANK = 238;

export function bankOf(game) {
  const [left, right] = BANK.map((offset) => across(game, offset));

  return { left, right, step: across(game, STEP), row: groundAt(game.terrain, left + 4) };
}

export const isAtBank = (game, x) => x >= across(game, STEP);

export const isFledFrom = (game, { x }) => isAtBank(game, heroNear(game, x).x);

const isBeforeBank = (game, { x, facing }) => isInOpenPool(game, x) && facing > 0;

// the stones it has before it: only from the open pool does it reach the bank
export const stonesOf = (game, boss) => (isBeforeBank(game, boss) ? bankOf : pavingOf)(game);

export const spotBefore = (game, boss) =>
  isBeforeBank(game, boss) ? across(game, BESIDE_BANK) : closePlace(game, boss.x);

// what falls on the step in the water bursts on the water
export const landingRow = (game, x) =>
  Math.min(highestSurfaceAt(game.terrain, x), surfaceAt(game.terrain, x) ?? Infinity);
