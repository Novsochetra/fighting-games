import { PHNOM_BANAN_SHRINE_DECKS } from './phnom-banan-shrine-sets.js';

// `walk` is the surface's row in the picture; what floats gives a row underfoot (`sink`)
const decks = (names, walk, rest = {}) =>
  Object.fromEntries(names.map((name) => [name, { file: `decks/${name}`, walk, ...rest }]));

export const PHNOM_BANAN_DECKS = {
  ...PHNOM_BANAN_SHRINE_DECKS,
  // the trunk's fronds stand over the walk row
  ...decks(['pbPalm160'], 8),
  // the Riverbank's own bamboo works
  ...decks(['pbRiverStage144', 'pbRiverPerch48'], 0),
  ...decks(['pbStubTower32', 'pbStubBroken32'], 0),
  // the naga stair's own: living roots over the torn stair, the broken pavilion over the drain,
  // and the first landing's gallery
  ...decks(['stRoots128'], 8),
  ...decks(['stPavilion112', 'pbGalleryRoof80'], 1),
  // the bridge's own (pb_zone_bridge_decks.py, pb_zone_bridge_house.py)
  ...decks(['brStage192'], 0),
  ...decks(['brRidge96'], 4),
  ...decks(['brRopeWalk96'], 20, { sink: 1 }),
  ...decks(['brRaft64'], 0, { sink: 1 }),
  ...decks(['pbDeepFloat64'], 0, { sink: 1 }),
  // the diggers' own timber in the Deep
  ...decks(['pbDeepWalk128', 'pbDeepCamp96'], 0),
  // its ropes are in the picture, up to the roof
  ...decks(['pbDeepHung112'], 64),
};
