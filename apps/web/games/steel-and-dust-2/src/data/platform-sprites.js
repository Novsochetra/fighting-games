// the decks are PixelLab sprites in assets/sprites/platforms/, drawn at the fighters' density.
// `topY` is the sprite row a fighter stands on; a deck's legs grow down to the ground by repeating
// the sprite's last row, so one sprite fits any height. The forests' braced trestle runs into its
// posts before that last row, which is the two posts alone; the night deck is the same trestle in
// Firefly Hollow's moonlight. The temples' lintel is a carved sandstone slab on two square pillars,
// whose last row is the pillars' cross-section
export const PLATFORM_SPRITES = {
  planks: { file: 'planks.png', width: 80, topY: 6, legs: [11, 68] },
  'planks-night': { file: 'planks-night.png', width: 80, topY: 6, legs: [11, 68] },
  scaffold: { file: 'scaffold.png', width: 80, topY: 6, legs: [11, 68] },
  catwalk: { file: 'catwalk.png', width: 80, topY: 4, legs: [10, 68] },
  rampart: { file: 'rampart.png', width: 80, topY: 5, legs: [9, 71] },
  slab: { file: 'slab.png', width: 80, topY: 2, legs: [37, 43] },
  lintel: { file: 'lintel.png', width: 80, topY: 3, legs: [12, 67] },
  oldtimber: { file: 'oldtimber.png', width: 80, topY: 6, legs: [9, 70] },
  lingaslab: { file: 'lingaslab.png', width: 80, topY: 5, legs: [9, 70] },
  mossledge: { file: 'mossledge.png', width: 80, topY: 12, legs: [10, 69] },
  logdeck: { file: 'logdeck.png', width: 80, topY: 24, legs: [20, 60] },
  brickslab: { file: 'brickslab.png', width: 80, topY: 2, legs: [17, 63] },
};
