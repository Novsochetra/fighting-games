import { each, inWall, strew } from './20-banteay-srei-dress-kit.js';

const ASH = ['burn-0', 'burn-9', 'burn-4', 'burn-9', 'burn-2', 'burn-0'];

const GALLERY = [
  [30, 'basket'],
  ...strew(ASH, [8, 280], 22),
  [76, 'burn-1'],
  [150, 'rubble-3'],
  [258, 'burn-8'],
];

const RUBBLE_TERRACE = [
  [296, 'rubble-0'],
  [324, 'rubble-4'],
  [350, 'rubble-2'],
  [372, 'burn-0'],
  ...inWall([
    [300, 'soot-0', 30],
    [344, 'crack-1', 60],
  ]),
  ...strew(['burn-2', 'burn-9', 'burn-4', 'burn-0'], [392, 540], 20, 'top'),
];

const HALL = [
  // on the zone's `oilFires`, whose flames burn over them
  ...each('oil-fire', [500, 600, 680]),
  ...strew(['burn-3', 'burn-7', 'burn-9', 'burn-0', 'burn-10'], [400, 720], 26),
  [530, 'burn-5'],
  ...each('soot-2', [404, 504], 36),
  [454, 'soot-1', 36],
  [572, 'gantry-burn-a', 'behind'],
  [652, 'gantry-burn-b', 'behind'],
];

const SIEGE_YARD = [
  ...strew(['burn-0', 'burn-9', 'raid-11', 'burn-4', 'burn-0'], [732, 1000], 24),
  [740, 'raid-6'],
  [838, 'raid-5'],
  [900, 'basket'],
  [920, 'raid-1'],
  [952, 'raid-0'],
  [984, 'raid-10'],
  [1000, 'basket'],
  [1018, 'offer-3'],
  [1028, 'moat-7'],
  ...strew(['burn-9', 'raid-8', 'burn-0'], [1060, 1150], 24),
  [1100, 'raid-7'],
  [852, 'gantry-burn-c', 'behind'],
  [1059, 'gantry-hoist', 'behind'],
  ...each('burn-9', [888], 'top'),
  ...inWall([
    [1012, 'soot-1', 4],
    [1080, 'crack-0', 40],
  ]),
];

export const BURN_DRESS = [...GALLERY, ...RUBBLE_TERRACE, ...HALL, ...SIEGE_YARD];
