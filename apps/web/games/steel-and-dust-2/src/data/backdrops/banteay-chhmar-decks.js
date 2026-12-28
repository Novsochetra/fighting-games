// the decks that are pictures of their own, as wide as their name says; `walk` is the surface's row
// in the picture (concepts/stages/banteay-chhmar/scripts/bc_decks_painted.py cuts the painted ones)
const decks = (names, walk = 0) =>
  Object.fromEntries(names.map((name) => [name, { file: `decks/${name}`, walk }]));

export const BANTEAY_CHHMAR_DECKS = {
  // the baray's: the granary's roof, the boat's prow, the bridge's rail and the cart's stakes stand over the walk
  ...decks(['bcBarnFloor80'], 51),
  ...decks(['bcRacingHull96'], 12),
  ...decks(['bcTrestle96'], 17),
  ...decks(['bcSunkCart64'], 12),
  // the causeway's lookout, its thatch over the walk
  ...decks(['bcLookout64'], 50),
  // the moat's landing, its ferns over the walk
  ...decks(['bcQuayLanding160'], 6),
  ...decks(['bcRootBridge160', 'bcShieldBridge144']),
  // a little moss on the wood and the stone
  ...decks(['bcLogStage64'], 4),
  ...decks(['bcBlockStage64', 'bcSunBlocks64'], 3),
  ...decks(['bcStackWalk112', 'bcStackWalk96', 'bcFallenBeam112', 'bcGongPlinth32'], 1),
  // the vault's lotus buds, the gantry's rail, the shed's thatch, the slab's ropes
  ...decks(['bcGalleryVault112'], 9),
  ...decks(['bcGalleryStage128'], 27),
  ...decks(['bcShedRoof80'], 4),
  ...decks(['bcRopeSlab48'], 20),
};
