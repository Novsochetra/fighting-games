// each boss's body as its art is drawn, in its own units (world pixels at scale 1, facing right):
// `hurtShape` is [behind its feet, top, width, height] of the body that takes blows, and `reach`
// the [ahead, top, width, height] of the shared swings, measured on each sheet's strike frames, so
// a blow lands where the weapon is drawn and a hero's blow lands where the body is
const COLOSSUS = {
  hurtShape: [17, 43, 34, 43],
  reach: {
    swipe: [2, -32, 40, 28],
    slam: [0, -32, 32, 32],
    charge: [2, -38, 27, 32],
  },
};

const SERPENT = { hurtShape: [8, 36, 20, 36] };

export const BOSS_BODIES = {
  khan: {
    hurtShape: [10, 33, 18, 33],
    reach: { swipe: [2, -29, 42, 29], slam: [0, -28, 27, 28] },
  },
  colossus: COLOSSUS,
  // his punch lands at his own chest height, over a standing hero: it swats jumpers
  guardian: {
    hurtShape: [16, 47, 33, 47],
    reach: { swipe: [4, -33, 37, 15], slam: [0, -30, 25, 30], charge: [2, -38, 20, 34] },
  },
  ironhorn: {
    hurtShape: [11, 31, 20, 31],
    reach: { swipe: [2, -36, 36, 36], slam: [0, -44, 37, 44] },
  },
  cobra: {
    ...SERPENT,
    reach: { swipe: [2, -51, 40, 50], slam: [0, -30, 26, 30] },
  },
  // her own sheet, drawn half as fine again: her coil and the fan of hoods round her trunk
  naga: {
    hurtShape: [10, 41, 21, 41],
    reach: { swipe: [5, -39, 26, 39], slam: [0, -24, 18, 24] },
  },
  // long and low over his four feet, his snout and tail far out to either side: the screen's edge
  // keeps all of him in sight
  crocKing: {
    halfWidth: 67,
    // his head, far ahead of his feet, where the wind-up's warning belongs
    head: { ahead: 46, up: 22 },
    hurtShape: [50, 24, 100, 24],
    reach: { swipe: [34, -18, 23, 18], slam: [36, -18, 22, 18] },
  },
  // her humanoid body stands over her feet and her scorpion's body runs back from them
  queen: {
    hurtShape: [12, 42, 31, 42],
    reach: { swipe: [2, -30, 48, 30], slam: [0, -32, 32, 32] },
  },
  gnoll: {
    hurtShape: [12, 36, 24, 36],
    reach: { swipe: [2, -34, 30, 34], slam: [0, -30, 26, 30] },
  },
  djinn: {
    hurtShape: [7, 39, 14, 39],
    reach: { swipe: [2, -36, 42, 36], slam: [0, -31, 24, 31] },
  },
  furnace: {
    hurtShape: [10, 40, 21, 40],
    reach: { swipe: [2, -36, 32, 36], slam: [0, -38, 49, 38] },
  },
  pharaoh: {
    hurtShape: [9, 37, 15, 37],
    reach: { swipe: [2, -44, 42, 44], slam: [0, -46, 24, 46] },
  },
  ox: {
    hurtShape: [12, 45, 26, 45],
    reach: { swipe: [2, -44, 37, 44], slam: [0, -40, 35, 40], charge: [2, -44, 26, 42] },
  },
  // he stands in the flood behind the road: his boxes are measured from the causeway's top, which
  // hides him under the belt
  yeak: {
    halfWidth: 30,
    head: { ahead: 2, up: 41 },
    hurtShape: [17, 48, 34, 48],
    reach: { swipe: [0, -14, 57, 6], slam: [8, -16, 50, 16] },
  },
  // on all fours, its tail left out: the paw strikes low and far, the slam crashes both paws down
  khla: {
    hurtShape: [22, 40, 54, 40],
    reach: { swipe: [4, -28, 37, 28], slam: [0, -30, 34, 30] },
  },
  // it stands in the pools behind the paving: its boxes are measured from the top of its coil
  falseNaga: {
    halfWidth: 14,
    head: { ahead: 12, up: 54 },
    hurtShape: [9, 62, 18, 62],
    reach: {
      falseNagaBite: [34, -26, 20, 20],
      falseNagaPeck: [18, -26, 18, 24],
      bladeTail: [11, -14, 34, 14],
    },
  },
};
