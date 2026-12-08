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
const DOORS = {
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
};

// the way in stands at the start of the road, cut by the road's edge as the way out is by its end
const WAY_IN_FEET_X = 20;
// the doorway's far frame and a strip of the wall beyond it stay on screen, so the black hole still
// reads as a door in a building rather than a gap at the edge
const SHOWN_PAST_DOORWAY = 40;

const screenEdgeOf = ({ width, opening }) => Math.min(width, opening[2] + SHOWN_PAST_DOORWAY);

function turnedRound({ width, opening: [left, top, right, bottom], steps: [foot, head] }) {
  return {
    opening: [width - right, top, width - left, bottom],
    steps: [width - foot, width - head],
  };
}

function doorPair([kind, door]) {
  const { file, width, feetY, opening, steps } = door;
  const [left, , right] = opening;
  const closing = {
    file: `doors/${file}.png`,
    width,
    paintedRight: screenEdgeOf(door),
    feetX: (left + right) / 2,
    feetY,
    doorway: { opening, steps, dark: true },
  };
  const wayIn = {
    ...closing,
    file: `doors/${file}-out.png`,
    feetX: WAY_IN_FEET_X + width - screenEdgeOf(door),
    doorway: { ...turnedRound(door), dark: true },
  };

  return [
    [kind, closing],
    [`${kind}Out`, wayIn],
  ];
}

const BY_KIND = Object.fromEntries(Object.entries(DOORS).flatMap(doorPair));

// the Bayon's building stands behind the hero at the start of the Tonle Sap in the lake's night
export const DOOR_SPRITES = {
  ...BY_KIND,
  bayonDoorNightOut: { ...BY_KIND.bayonDoorOut, file: 'doors/bayon-out-night.png' },
};
