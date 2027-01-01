import { archOf } from '../hollow-shapes.js';
import { gridOf } from './28-banteay-srei-dawn-grid.js';
import { ROAD_DECKS, ROAD_DRESS } from './28-banteay-srei-dawn-road-dress.js';

const { at, floors } = gridOf(4);

const YARD = 0;
const HUMP = 24;
const DRAIN = -8;
const DIKE = 48;
const SLUICE = -16;
const CAMP = 64;
const STONE_YARD = 16;
const PADDY = -16;

const GROUND = [
  // over a hump at the end of the hamlet's yard
  [10, 8],
  [11, HUMP],
  [14, 8],
  // the brick drain under the dike, and the treads out of it
  [15, DRAIN],
  [24, 16],
  [25, 32],
  [26, DIKE],
  // the sluice gap
  [34, SLUICE],
  [39, 16],
  [40, 40],
  // the sugar camp on its high bank
  [42, 56],
  [43, CAMP],
  // down to the raiders' stone yard
  [54, 48],
  [55, 32],
  [56, STONE_YARD],
];

const HOLLOWS = [
  ...archOf(at(28), at(33), { spring: 8, crown: 24 }),
  ...archOf(at(45), at(52), { spring: 8, crown: 40 }),
];

export const SUGAR_PALM_ROAD = {
  label: 'The Sugar-Palm Road',
  scene: 'road',
  screens: 3,
  tiles: 'sd-road',
  ambience: { wind: 0.12, water: 0.12 },
  ground: floors({ from: YARD, to: 1152 }, GROUND),
  flood: {
    still: true,
    basins: [
      [at(15), at(24), DRAIN + 4],
      [at(28), at(33), PADDY],
      [at(34), at(39), SLUICE + 10],
      [at(45), at(52), PADDY],
    ],
  },
  hollows: HOLLOWS,
  platforms: [
    ...ROAD_DECKS,
    { at: at(26) - 172, width: 172, top: DIKE, kind: 'sdDrainWalk172', roof: true },
    { at: at(34) - 4, width: 132, top: DIKE, kind: 'sdSluiceDeck132', roof: true },
  ],
  breakables: [],
  waves: [
    { kinds: ['grunt', 'knife', 'grunt'], at: at(6) },
    { kinds: ['knife', 'sling', 'grunt', 'assassin'], at: at(44) },
    { kinds: ['shield', 'grunt', 'bomber', 'knife'], at: at(61) },
  ],
  dress: ROAD_DRESS,
};
