import { archOf } from '../hollow-shapes.js';
import { CAUSEWAY_DRESS } from './28-banteay-srei-dawn-causeway-dress.js';
import { gridOf } from './28-banteay-srei-dawn-grid.js';

const { at, floors } = gridOf(8);

const FIELD = 16;
const WAY = 48;
const COURT = 16;
const BAY = -8;
const PASSAGE = 0;
const PLAZA = 40;
const LANDING = 8;
const DEEP = -48;
const WATER = -8;

const GROUND = [
  // up onto the paved way
  [-10, 32],
  [-9, WAY],
  // it breaks off before the gallery's court
  [4, 24],
  [5, COURT],
  // a sunken bay under the lost beam
  [13, BAY],
  [16, COURT],
  // the low passage under the great tree's terrace
  [29, PASSAGE],
  [49, 16],
  [50, 32],
  // the court before the east gate
  [51, PLAZA],
  // the landing
  [62, 24],
  [63, LANDING],
  // the moat's edge
  [65, DEEP],
];

// the way stands on an open arch, the lake behind it
const ARCH = archOf(at(-5), at(0), { spring: 8, crown: 24 }).map((hollow) => [
  ...hollow,
  undefined,
  { bare: true },
]);

const BEAM_FOOT = 56;
const TERRACE = [
  [at(34), 72],
  [at(38), 80],
  [at(42), 72],
];
const TERRACE_WIDTH = 64;

export const CAUSEWAY = {
  label: 'The Causeway',
  scene: 'way',
  screens: 3,
  tiles: 'sd-way',
  ambience: { wind: 0.14 },
  ground: floors({ from: FIELD, to: 1152 }, GROUND),
  flood: {
    still: true,
    basins: [[at(65), 1302, WATER, { look: 'moat', falls: false, open: true }]],
  },
  hollows: ARCH,
  blocks: TERRACE.map(([from, top]) => [
    from,
    from + TERRACE_WIDTH,
    top,
    BEAM_FOOT,
    { paintedUnder: true },
  ]),
  platforms: [
    ...TERRACE.map(([from, top]) => ({
      at: from,
      width: TERRACE_WIDTH,
      top,
      kind: 'tile',
      bare: true,
      roof: true,
    })),
    // the gallery's beams, which its picture shows
    { at: 92, width: 112, top: 96, kind: 'tile', bare: true, roof: true },
    { at: 263, width: 192, top: 95, kind: 'tile', bare: true, roof: true },
    { at: 464, width: 91, top: 39, kind: 'sdWayStage91', roof: true },
    { at: 1048, width: 126, top: WATER + 8, kind: 'sdWayBoat126', floats: 8 },
  ],
  breakables: [],
  crate: -244,
  waves: [
    { kinds: ['knife', 'grunt', 'sling', 'grunt'], at: at(0) },
    { kinds: ['shield', 'knife', 'assassin', 'grunt'], at: at(19) },
    { kinds: ['bomber', 'grunt', 'assassin', 'knife'], at: at(36) },
    { kinds: ['shield', 'sling', 'knife', 'sawyer'], from: 'left', at: at(56) },
  ],
  dress: CAUSEWAY_DRESS,
};
