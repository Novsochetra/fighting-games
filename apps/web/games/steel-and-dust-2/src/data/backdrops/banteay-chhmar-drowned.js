// what lies under each zone's clear water, by its scene: `things` ([offset, piece of dressing, the row
// of its foot, 'behind' for past the piers]), `shoals` of minnows that show only under the line, and a
// `floor` of stones. Things stand only where the water is deep: over shallow ground they would lie on
// the ground's face
const BARAY = {
  shoals: [
    { x: [668, 726], y: 176, count: 4 },
    { x: [1040, 1124], y: 171, count: 5, start: 200 },
  ],
};

const CAUSEWAY = {
  floor: { row: 198, spans: [[0, 1152]] },
  things: [
    [34, 'bc-weed-b', 216],
    [150, 'bc-stems-mid', 214, 'behind'],
    [368, 'bc-stems-mid', 216],
    [398, 'bc-weed-c', 216],
    [524, 'bc-weed-a', 216],
    [596, 'bc-weed-b', 216],
    [646, 'bc-stems-low', 216],
    [774, 'bc-stems-deep', 216],
    [786, 'bc-bubbles', 214],
    [806, 'bc-weed-c', 214, 'behind'],
    [1010, 'bc-weed-b', 216],
    [1128, 'bc-stems-low', 216],
  ],
  shoals: [
    { x: [380, 470], y: 196, count: 6 },
    { x: [560, 660], y: 202, count: 5, start: 260 },
    { x: [712, 836], y: 193, count: 8, ticks: 640, start: 120 },
  ],
};

const MOAT = {
  shoals: [
    { x: [150, 330], y: 205, count: 6, ticks: 760 },
    { x: [700, 900], y: 207, count: 5, ticks: 700, start: 300 },
  ],
};

const GALLERY = {
  things: [
    [-74, 'bc-sunk-plinth', 217],
    [128, 'bc-weed-c', 216],
    [244, 'bc-sunk-blocks', 218],
    [356, 'bc-weed-b', 216],
    [404, 'bc-sunk-stack', 217],
    [630, 'bc-sunk-blocks', 218],
    [672, 'bc-weed-a', 216],
    [1006, 'bc-weed-c', 216],
    [1250, 'bc-sunk-plinth', 217],
    [1296, 'bc-weed-b', 216],
    [1440, 'bc-sunk-stack', 217],
  ],
  shoals: [{ x: [760, 820], y: 179, count: 3, ticks: 620 }],
};

const HEART = { shoals: [{ x: [1002, 1128], y: 171, count: 3, ticks: 900 }] };

export const BANTEAY_CHHMAR_DROWNED = {
  baray: BARAY,
  causeway: CAUSEWAY,
  moat: MOAT,
  gallery: GALLERY,
  heart: HEART,
};
