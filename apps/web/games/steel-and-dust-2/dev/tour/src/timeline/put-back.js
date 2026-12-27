import { createRoadHazards } from '../../../../src/sim/hazards/road-hazards.js';
import { slabDecks } from '../../../../src/sim/hazards/roof-slabs.js';
import { stowOnDecks } from './seek-decks.js';

// what plays once in a run and would else lie wherever it ended, however the tour goes along the road
const PLAYS_ONCE = [
  'lures',
  'luresBelow',
  'lamps',
  'derricks',
  'wading',
  'breakables',
  'timberProps',
  'fallingBlocks',
  'slabs',
];
// the decks those have put on the road, or taken from it
const OWN_DECKS = new Set(['weakStone', 'fallenBlock']);

const hasNewDecks = ({ slabs, fallingBlocks }) =>
  slabs.some(({ state }) => state !== 'whole') ||
  fallingBlocks.some(({ stays, state }) => stays && state === 'landed');

// the ground's picture is laid anew for every new list of decks, so the road keeps the one it has till
// a deck of it has really changed, and the weak stones that lie in it with it
export function putBack(game, mission) {
  const fresh = createRoadHazards(mission);
  const isChanged = hasNewDecks(game);
  const names = PLAYS_ONCE.filter((name) => name !== 'slabs' || isChanged);
  Object.assign(game, Object.fromEntries(names.map((name) => [name, fresh[name]])));
  stowOnDecks(game, mission);

  if (isChanged) {
    const standing = game.terrain.platforms.filter(({ kind }) => !OWN_DECKS.has(kind));
    game.terrain = { ...game.terrain, platforms: [...standing, ...slabDecks(fresh.slabs)] };
  }
}
