import { isDeep } from '../../data/missions/floods.js';
import { groundAt, highestSurfaceAt } from '../../data/missions/terrain.js';
import { missionOf } from './mission.js';

const STEP = 2;

export const isUnder = (terrain, x, y) => Boolean(terrain.floods) && isDeep(terrain, x, y);

// on a road that asks (`raidersKeepDry` on its mission) a raider may walk in over deep water, if a deck
// lies over all of it
export function isDecked(game, from, to) {
  if (!missionOf(game).raidersKeepDry) {
    return false;
  }

  for (let x = from; x <= to; x += STEP) {
    if (isUnder(game.terrain, x, highestSurfaceAt(game.terrain, x))) {
      return false;
    }
  }

  return true;
}

// the row of one who walks in by the decks (`byDeck`): the road, or over deep water the deck there
export function deckRow(terrain, x) {
  const ground = groundAt(terrain, x);

  return isUnder(terrain, x, ground) ? highestSurfaceAt(terrain, x) : ground;
}

export const entryRow = (game, x) =>
  missionOf(game).raidersKeepDry ? deckRow(game.terrain, x) : groundAt(game.terrain, x);
