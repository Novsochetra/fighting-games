// every road but the Tonle Sap's ends at a building seen three-quarters on from the left, in
// assets/sprites/props/doors/: steps rise from the road to a black doorway in its left wall, which
// faces them and stands open, and the hero climbs them and runs straight in, with nothing to smash.
// Each road opens on its own building turned round, its doorway and steps on the right, which the
// hero comes out of and down, so a road starts and ends at the same door.
// `opening` is the doorway, [left, top, right, bottom] in the sprite's own pixels, its sill on the
// porch; `steps` the columns the hero climbs over, [foot, head]; tools/side_doors.py prints both.
// `feetY` is the row set on the road: on a road whose paved top shows below the fighters' feet, a
// row above the base, so the base is laid over that top; on one whose paved lip shows above their
// feet, a row or two below the sprite, so the base stands on that lip.
// The screen's edge cuts the building just past its doorway, so the hero runs off the road into
// it; the rest of it stands on past the road's end, unseen
export const DOORS = {
  pineRidgeDoor: {
    file: 'pine-ridge',
    width: 340,
    feetY: 247,
    opening: [120, 109, 142, 189],
    steps: [0, 58],
  },
  oldGroveDoor: {
    file: 'old-grove',
    width: 238,
    feetY: 232,
    opening: [92, 89, 109, 169],
    steps: [0, 63],
  },
  bambooPassDoor: {
    file: 'bamboo-pass',
    width: 244,
    feetY: 214,
    opening: [87, 95, 107, 175],
    steps: [0, 39],
  },
  raiderCampDoor: {
    file: 'raider-camp',
    width: 336,
    feetY: 231,
    opening: [148, 94, 167, 174],
    steps: [0, 57],
  },
  emberWoodsDoor: {
    file: 'ember-woods',
    width: 380,
    feetY: 267,
    opening: [143, 122, 159, 202],
    steps: [0, 65],
  },
  fireflyHollowDoor: {
    file: 'firefly-hollow',
    width: 254,
    feetY: 195,
    opening: [106, 59, 120, 139],
    steps: [0, 56],
  },
  sandstormPassDoor: {
    file: 'sandstorm-pass',
    width: 314,
    feetY: 205,
    opening: [124, 57, 147, 137],
    steps: [0, 68],
  },
  ironWorksDoor: {
    file: 'iron-works',
    width: 198,
    feetY: 182,
    opening: [69, 55, 86, 135],
    steps: [0, 47],
  },
  mirageTempleDoor: {
    file: 'mirage-temple',
    width: 360,
    feetY: 214,
    opening: [119, 80, 136, 160],
    steps: [0, 54],
  },
  wardenFortressDoor: {
    file: 'warden-fortress',
    width: 278,
    feetY: 216,
    opening: [109, 92, 140, 172],
    steps: [0, 41],
  },
  angkorWatDoor: {
    file: 'angkor-wat',
    width: 294,
    feetY: 268,
    opening: [110, 131, 128, 211],
    steps: [0, 57],
  },
  bayonDoor: {
    file: 'bayon',
    width: 256,
    feetY: 200,
    opening: [95, 58, 115, 138],
    steps: [0, 62],
  },
  phnomKulenDoor: {
    file: 'phnom-kulen',
    width: 338,
    feetY: 359,
    opening: [129, 215, 146, 284],
    steps: [0, 75],
  },
  // Koh Ker opens on a laterite rest house of its own (turned round, `kohKerEntryDoorOut`) and
  // ends at the summit's sanctuary
  kohKerEntryDoor: {
    file: 'koh-ker-in',
    width: 390,
    feetY: 295,
    opening: [135, 147, 152, 227],
    steps: [0, 68],
  },
  kohKerDoor: {
    file: 'koh-ker',
    width: 344,
    feetY: 359,
    opening: [114, 196, 141, 275],
    steps: [0, 84],
  },
  // Bokor's beacon house on the hotel's roof (concepts/stages/bokor/scripts/bk_door.py)
  bokorDoor: {
    file: 'bokor',
    width: 344,
    feetY: 299,
    opening: [126, 154, 148, 234],
    steps: [0, 73],
  },
  // Koh Rong's keeper's storehouse on the cove's quay (concepts/stages/koh-rong/scripts/kr_door.py)
  kohRongDoor: {
    file: 'koh-rong',
    width: 240,
    feetY: 212,
    opening: [79, 79, 104, 159],
    steps: [0, 53],
  },
  // Banteay Srei's sanctuary hall on the court's plinth
  // (concepts/stages/banteay-srei-20/scripts/bs_door.py)
  banteaySreiDoor: {
    file: 'banteay-srei',
    width: 324,
    feetY: 269,
    opening: [94, 135, 118, 215],
    steps: [0, 58],
    // as much of the hall as the court's plinth has room for
    shownPast: 120,
  },
  // Phnom Da's tower on its hill
  // (concepts/stages/phnom-da/scripts/pd_door.py)
  phnomDaDoor: {
    file: 'phnom-da',
    width: 242,
    // its porch's sill: the road climbs its stair as ground, so the porch is set on the road
    feetY: 228,
    // turned round on the next road it stands on its own base, and the hero comes down that stair
    baseY: 260,
    opening: [70, 156, 89, 227],
    steps: [1, 33],
    // the whole tower, its plinth running on past the screen's edge
    shownPast: 143,
  },
  // Sambor Prei Kuk's gate pavilion on the lions' terrace, the last door of the game
  // (tools/side_doors.py --own)
  samborPreiKukDoor: {
    file: 'sambor-prei-kuk',
    width: 276,
    feetY: 230,
    opening: [97, 87, 118, 167],
    steps: [0, 63],
    // as much of the pavilion as stands clear of the pier that leans before it
    shownPast: 54,
  },
};
