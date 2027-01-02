import { berthIn } from '../ambushes.js';
import { onBoat } from './13-tonle-sap-boats.js';
import { designOf } from './13-tonle-sap-design.js';

const { at, floors, painted, gaps, highWays, highSteps, boards, standing } = designOf(-100);

const ROAD = { from: -150, to: 1590, row: 176 };
// the tiles are cut by whole blocks, and the road before this one ends within one
const FIRST_BLOCK = -164;
// the boats' boards lift and sink, so the ground under them lies deeper than they ever do
const GROUND = [
  [-48, 184],
  // the long narrow boat, the fishing platform on its posts, and the rowing boat behind it
  [196, 200],
  [438, 152],
  [594, 200],
  // the cargo boat's bow, its deck and its stern
  [698, 176],
  [732, 184],
  [953, 176],
  // the buoy, and the engine ship
  [992, 144],
  [1028, 176],
  [1334, 168],
  // the raiders' ram, the log, and the knee of the forest's first tree
  [1370, 192],
  [1485, 200],
  [1558, 192],
  [1566, 184],
  [1574, 176],
  [1582, 168],
  [1588, 160],
  [1625, 168],
];
// the forest's own bank begins
const BANK = [1632, 160];

const BOARDS = [
  ...onBoat('marketRaft', boards([[-46, 232, 176]])),
  ...onBoat('longboat', boards([[205, 221, 192]])),
  ...onBoat('rowingBoat', boards([[594, 98, 196]])),
  ...onBoat(
    'cargoBoat',
    boards([
      [704, 28, 168],
      [732, 221, 183],
      [953, 32, 172],
    ]),
  ),
  ...onBoat('buoy', boards([[998, 24, 143]])),
  ...onBoat(
    'ship',
    boards([
      [1034, 300, 170],
      [1334, 24, 164],
    ]),
  ),
  ...onBoat('ram', boards([[1380, 105, 187]])),
  ...onBoat('log', boards([[1485, 73, 192]])),
  ...boards([
    [1558, 8, 185],
    [1566, 8, 178],
    [1574, 8, 170],
    [1582, 6, 162],
    [1588, 37, 158],
    [1625, 7, 164],
  ]),
];

const HIGH_WAYS = [
  // the cargo boat's roof, a little lower at its ends
  ...onBoat(
    'cargoBoat',
    highSteps([
      [749, 13, 128],
      [762, 174, 121],
      [936, 12, 127],
    ]),
  ),
  // the chest, the table on the ship's mast, the roof of her engine hall, and the wheelhouse on it
  ...onBoat(
    'ship',
    highWays([
      [1255, 28, 152],
      [1256, 40, 114],
      [1046, 192, 114],
    ]),
  ),
  ...onBoat(
    'ship',
    highSteps([
      [1052, 20, 80],
      [1072, 24, 74],
      [1096, 27, 69],
    ]),
  ),
  // the drums on the ram
  ...onBoat('ram', highWays([[1384, 34, 164]])),
];

export const BOAT_CHASE = {
  label: 'Boat Chase',
  scene: 'chase',
  screens: 3.75,
  tiles: 'ts-forest',
  ground: floors(ROAD, [...GROUND, BANK]),
  hollows: painted({ ...ROAD, from: FIRST_BLOCK, to: at(BANK[0]) }, GROUND),
  moats: gaps([
    [186, 205],
    [426, 448],
    [692, 704],
    [985, 998],
    [1022, 1034],
    [1358, 1380],
  ]),
  platforms: [...BOARDS, ...HIGH_WAYS],
  crateAt: at(480),
  breakables: [
    [at(150), 'basket', 184 - 176],
    [at(880), 'crate', 184 - 183],
    [at(1066), 'jar', 176 - 170],
  ],
  // the forest's first tree stands before its bank, its roots down in the water
  dress: [[at(1598.5), 'ts-chase-knee', -48]],
  waves: [
    { ...berthIn(['knife', 'assassin', 'scrapper'], [at(250)], 'tsRaiderLong'), at: at(240) },
    {
      ...berthIn(['shield', 'knife', 'jackal', 'bomber'], [at(526), at(452)], 'tsRaiderRaft'),
      at: at(500),
    },
    {
      ...berthIn(['assassin', 'scrapper', 'knife'], [at(810)], 'tsRaiderLong'),
      at: at(770),
      standing: [standing('sling', 900, 121)],
    },
    {
      ...berthIn(
        ['shield', 'scrapper', 'jackal', 'assassin'],
        [at(1160), at(1066)],
        'tsRaiderRaft',
      ),
      at: at(1080),
      standing: [standing('sling', 1170, 114), standing('bomber', 1222, 114)],
    },
    {
      ...berthIn(['knife', 'assassin', 'scrapper', 'jackal'], [at(1240)], 'tsRaiderLong'),
      at: at(1310),
      standing: [standing('shield', 1450, 190)],
    },
  ],
};
