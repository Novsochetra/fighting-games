import { NEAK_PEAN_TEMPLE_DECKS } from './neak-pean-decks-temple.js';

// `walk` is the surface's row in the picture; what floats gives a row underfoot (`sink`)
const decks = (names, walk, rest = {}) =>
  Object.fromEntries(names.map((name) => [name, { file: `decks/${name}`, walk, ...rest }]));

export const NEAK_PEAN_DECKS = {
  ...NEAK_PEAN_TEMPLE_DECKS,
  ...decks(['npEdgeSluice128'], 10),
  ...decks(['npEdgeHut96'], 52),
  ...decks(['npEdgeBridge112'], 0),
  // its rail and the rope along it stand over the walk
  ...decks(['npEdgeWalk80', 'npEdgeWalk56'], 19),
  // the causeway's own
  ...decks(['cwWalk32High', 'cwWalk48High'], 0),
  // its rail stands over the walk
  ...decks(['cwLookout48'], 33),
  ...decks(['cwFerry32'], 1, { sink: 1 }),
};
