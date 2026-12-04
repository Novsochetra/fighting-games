// every road ends at a building seen three-quarters on from the left, in
// assets/sprites/props/doors/: steps rise from the road to a black doorway in its left wall, which
// faces them and stands open, and the hero climbs them and runs straight in, with nothing to smash.
// The next road opens on the same building turned round, its doorway and steps on the right, which
// the hero comes out of and down.
// `opening` is the doorway, [left, top, right, bottom] in the sprite's own pixels, its sill on the
// porch; `steps` the columns the hero climbs over, [foot, head], both measured on the picture.
// `feetY` is the row set on the road: on a road whose paved top shows below the fighters' feet, a
// row above the base, so the base is laid over that top. `outFeetY`, where the next road's top
// stands differently, is that row for the building turned round at its start.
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
    width: 328,
    feetY: 224,
    opening: [130, 66, 148, 146],
    steps: [0, 78],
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
    feetY: 202,
    outFeetY: 205,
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

function closingDoor([kind, door]) {
  const { file, width, feetY, opening, steps } = door;
  const [left, , right] = opening;

  return [
    kind,
    {
      file: `doors/${file}.png`,
      width,
      screenEdge: screenEdgeOf(door),
      feetX: (left + right) / 2,
      feetY,
      doorway: { opening, steps },
    },
  ];
}

function wayIn([kind, door]) {
  const [, closing] = closingDoor([kind, door]);

  return [
    `${kind}Out`,
    {
      ...closing,
      file: `doors/${door.file}-out.png`,
      feetX: WAY_IN_FEET_X + door.width - screenEdgeOf(door),
      feetY: door.outFeetY ?? door.feetY,
      doorway: turnedRound(door),
    },
  ];
}

const ROADS = Object.entries(DOORS);

// the last road's door has no next road to open on
export const DOOR_SPRITES = Object.fromEntries([
  ...ROADS.map(closingDoor),
  ...ROADS.slice(0, -1).map(wayIn),
]);
