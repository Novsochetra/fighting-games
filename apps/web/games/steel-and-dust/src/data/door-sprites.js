// every road but the Tonle Sap's ends at a building seen three-quarters on from the left, in
// assets/sprites/props/doors/: steps rise from the road to a black doorway in its left wall, which
// faces them and stands open, and the hero climbs them and runs straight in, with nothing to smash.
// The next road opens on the same building turned round, its doorway and steps on the right, which
// the hero comes out of and down.
// `opening` is the doorway, [left, top, right, bottom] in the sprite's own pixels, its sill on the
// porch; `steps` the columns the hero climbs over, [foot, head]; tools/side_doors.py prints both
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
    width: 304,
    feetY: 341,
    opening: [150, 140, 166, 220],
    steps: [0, 121],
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
    width: 408,
    feetY: 312,
    opening: [139, 139, 159, 219],
    steps: [0, 93],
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
    width: 288,
    feetY: 222,
    opening: [118, 92, 134, 172],
    steps: [0, 50],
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
    width: 334,
    feetY: 348,
    opening: [123, 173, 137, 253],
    steps: [0, 95],
  },
  phnomKulenDoor: {
    file: 'phnom-kulen',
    width: 338,
    feetY: 359,
    opening: [129, 215, 146, 284],
    steps: [0, 75],
  },
};

// the way in stands at the start of the road, its left edge on the road's edge
const WAY_IN_FEET_X = 20;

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
    paintedRight: width,
    feetX: (left + right) / 2,
    feetY,
    doorway: { opening, steps, dark: true },
  };
  const wayIn = {
    ...closing,
    file: `doors/${file}-out.png`,
    feetX: WAY_IN_FEET_X,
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
