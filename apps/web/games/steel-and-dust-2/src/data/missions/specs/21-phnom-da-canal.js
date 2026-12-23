import { boatIn } from '../ambushes.js';
import { CANAL_DRESS } from './21-phnom-da-canal-dress.js';
import { gridOf } from './21-phnom-da-grid.js';

const { at, floors } = gridOf(8);

const NEAR_BANK = at(0);
const LAKE = [at(6), at(68)];
const FAR_BANK = at(75);

// an upper way at both landings: the shelter over the log drum, and past the ferry's canopy the
// mooring frame, then the ridge of the far stage's stall, painted with that stage
const ROOFS = [
  { at: 2, width: 64, top: 48, kind: 'pdCanalShelter', roof: true },
  // what stands of the old jetty, a hop from the canopy as she goes by it, painted with its piles
  { at: 302, width: 64, top: 48, kind: 'tile', bare: true, roof: true },
  // the old water gate's kerb in mid-canal and the head of its tall pier, painted with it
  { at: at(27) + 4, width: 96, top: 64, kind: 'tile', bare: true, roof: true },
  { at: at(27) + 141, width: 32, top: 88, kind: 'tile', bare: true, roof: true },
  // past the gate what is left of the way over, low, then the trunk of the drowned tree
  { at: 682, width: 64, top: 32, kind: 'tile', bare: true, roof: true },
  { at: 846, width: 64, top: 48, kind: 'tile', bare: true, roof: true },
  { at: LAKE[1] + 12, width: 44, top: 48, kind: 'pdMooringFrame', roof: true },
  { at: LAKE[1] + 70, width: 48, top: 56, kind: 'tile', bare: true, roof: true },
];

// they hold the canal: one looks out from the old jetty, one from the gate's kerb over the arch, one from
// the last boards past it, by his lamp, one from the mooring frame, and each leaps down onto the ferry as
// she comes by under him
const LOOKOUTS = [
  { kind: 'knife', at: 314, rise: 48 },
  { kind: 'poler', at: at(27) + 26, rise: 64 },
  { kind: 'poler', at: 702, rise: 32 },
  { kind: 'diver', at: LAKE[1] + 22, rise: 48 },
];

// raiders come by their own boats, two men in a longboat from ahead and one in a punt from behind; the
// slinger rides in on the roof of a sampan, a third height to fight on over open water; a
// side is open only while a boat can start over the water there: the right until the far stage is
// near, the left once the near one is well behind, so the last two rafts come in one after the other
const WAVES = [
  { ...boatIn(['poler', 'poler']), at: 150 },
  { ...boatIn(['diver', 'sling'], ['pdPunt', 'pdSampan']), at: 430 },
  {
    ...boatIn(['diver', 'oarsman', 'poler'], [['pdRaft', 'pdRaftOpen'], 'pdLongboat']),
    at: 500,
  },
];

// the rope ferry over the old canal: the levee comes down to the village's stage, one deck carries
// the hero over open water, and the rain meets him half way
export const OLD_CANAL = {
  label: 'The Old Canal',
  scene: 'canal',
  screens: 3,
  tiles: 'pd-fields',
  ambience: {
    frogs: [
      [200, 0.22],
      [800, 0.08],
    ],
    wind: 0.25,
    calls: { creak: 9 },
    water: 0.4,
    rain: [
      [100, 0.1],
      [340, 0.35],
      [900, 0.8],
    ],
  },
  // the levee's head stands over the fields' water, and three broad steps go down it to the bank
  ground: floors({ from: 32, to: 1152 }, [
    [-17, 48],
    [-11, 32],
    [-7, 16],
    [-3, 0],
  ]),
  lake: LAKE,
  wash: 'silt',
  // the flood lies still here: the decks are at the road's own height, over it
  flood: { levels: [-12, -12, -12, -12] },
  // its egrets fly in the scene's air, over the crossing's first half only
  egrets: false,
  // the ground ends at the water, and each landing stands out over it from there
  hollows: [
    [NEAR_BANK, LAKE[0], 0],
    [LAKE[1], FAR_BANK, 0],
  ],
  piers: ['pdStageNear', 'pdStageFar'],
  platforms: ROOFS,
  boats: ['pdFerry'],
  raiderBoat: ['pdPunt', 'pdLongboat'],
  // a log, a snag, then a dugout keel up, the last clear of the far stage
  drift: { sheet: 'pdCanalDrift', frames: [0, 1, 2], first: 230, every: 200 },
  dress: CANAL_DRESS,
  // the raiders' loot is up with their lookout, and somebody hid his savings under the stone
  // bud of the tall pier
  breakables: [
    [339, 'fishTraps', 'top'],
    [at(27) + 149, 'finial', 'top'],
  ],
  posted: LOOKOUTS,
  waves: WAVES,
};
