import { each, inWall, overLip, strew } from './20-banteay-srei-dress-kit.js';

const PAVED_WAY = [
  ...each('torch', [60, 252]),
  ...strew(['wall-0', 'wall-7', 'rubble-4', 'wall-1', 'wall-7'], [8, 272], 24),
  [118, 'raid-0'],
  [148, 'raid-2'],
  [176, 'rubble-0'],
  [226, 'offer-0'],
];

const WALL_WALK = [
  ...strew(['wall-0', 'wall-7', 'wall-2', 'wall-1', 'wall-3', 'wall-6'], [372, 592], 20),
  [496, 'wall-5'],
  [560, 'basket'],
  [576, 'wall-8'],
  ...strew(['rubble-3', 'wall-7', 'rubble-1', 'wall-0'], [600, 720], 22),
  ...each('wall-7', [456, 690], 'top'),
  [592, 'gantry-wall', 'behind'],
];

const WALL_BODY = [
  ...overLip([380, 444, 520, 584, 682], ['vine-2', 'vine-0', 'vine-1'], [40, 20, 30]),
  ...inWall([
    [392, 'band-lotus', 22],
    [488, 'band-rosette', 22],
    [544, 'band-lotus', 22],
    [408, 'false-door', 76],
    [568, 'false-window', 58],
    [430, 'niche', 60],
    [530, 'niche', 60],
    [430, 'soot-1', 38],
    [530, 'soot-0', 38],
    [470, 'crack-2', 76],
    [586, 'crack-1', 74],
    [456, 'carved-5', 52],
    [500, 'carved-2', 66],
    [384, 'moss-0', 30],
    [552, 'moss-1', 44],
    [520, 'gecko', 34],
    [664, 'crack-0', 44],
    [700, 'carved-1', 40],
    [324, 'band-lotus', 22],
    [290, 'carved-3', 18],
  ]),
];

const HOLLOW = [
  ...each('root-hang', [728, 776, 808], 'hang'),
  [752, 'nest-root', 'hang'],
  [742, 'wall-5'],
  [768, 'lamp-shelf'],
  [792, 'rubble-2'],
];

const SUNK_COURT = [
  [1000, 'gate-great', 'behind'],
  ...each('torch', [744, 1136]),
  ...strew(['wall-7', 'rubble-4', 'wall-0', 'rubble-1'], [820, 900], 20),
  ...strew(['wall-0', 'wall-7', 'rubble-4'], [976, 1060], 21),
  [838, 'raid-5'],
  [860, 'basket'],
  [880, 'raid-10'],
  [912, 'rubble-5'],
  [1100, 'rubble-4'],
  ...inWall([
    [830, 'soot-2', 54],
    [1110, 'spout', 40],
  ]),
];

export const WALL_DRESS = [...PAVED_WAY, ...WALL_WALK, ...WALL_BODY, ...HOLLOW, ...SUNK_COURT];
