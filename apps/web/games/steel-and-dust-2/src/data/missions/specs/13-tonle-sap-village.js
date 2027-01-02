import { designOf } from './13-tonle-sap-design.js';
import { VILLAGE_DRESS } from './13-tonle-sap-village-dress.js';

const { at, floors, hollows, gaps, highWays, boards, standing } = designOf(68);

const GROUND = [
  // down from the gatehouse to the water's edge, over it, and up the old stone bank
  [-240, 176],
  [-224, 184],
  [-96, 176],
  [-32, 168],
  [0, 160],
  [48, 152],
  [80, 136],
  // the broken pier, and the two boats under the tall house
  [128, 160],
  [168, 192],
  // the pier under the lookout, and the raft
  [438, 152],
  [568, 176],
  // the covered boat, and the tree's root
  [740, 192],
  [960, 176],
  // the tree's islet
  [1008, 160],
  [1056, 168],
  // the smoke house, and the far bank
  [1248, 152],
  [1552, 144],
  [1584, 128],
  // the way down to the market begins
  [1792, 144],
];

const PAINTED = [
  [96, 128, 152],
  [128, 160, 160],
  [192, 432, 192],
  [432, 560, 152],
  [560, 736, 176],
  [736, 960, 192],
  [960, 976, 176],
  [1088, 1248, 168],
  [1248, 1552, 152],
];

const BOARDS = [
  [119, 48, 153],
  [194, 112, 185],
  [322, 112, 186],
  [742, 208, 187],
  // the rope bridge, sagging to its middle
  [1088, 16, 160],
  [1104, 16, 162],
  [1120, 16, 164],
  [1136, 16, 166],
  [1152, 32, 167],
  [1184, 16, 166],
  [1200, 16, 163],
  [1216, 16, 160],
  [1232, 16, 157],
];

const HIGH_WAYS = [
  // the tall house's porch
  [192, 240, 112],
  // the covered boat's roof, the mooring post's shelf and its top, and the bough, a foot's width
  // from it
  [792, 112, 155],
  [892, 32, 140],
  [886, 16, 108],
  [902, 112, 109],
  // the other mooring post's shelf and top, and the smoke house's roof
  [1212, 32, 135],
  [1236, 16, 103],
  [1264, 272, 78],
];

export const STILT_VILLAGE = {
  label: 'Stilt Village',
  scene: 'village',
  screens: 4.5,
  tiles: 'ts-bank',
  ground: floors({ from: -300, to: 1878, row: 168 }, GROUND),
  hollows: hollows(PAINTED),
  moats: gaps([
    [-192, -168],
    [168, 192],
    [306, 322],
  ]),
  platforms: [...boards(BOARDS), ...highWays(HIGH_WAYS)],
  crateAt: at(500),
  breakables: [
    [at(-48), 'basket'],
    [at(664), 'basket'],
    [at(1506), 'jar'],
  ],
  waves: [
    { kinds: ['knife', 'assassin'], at: at(70), standing: [standing('sling', 268, 112)] },
    { kinds: ['scrapper', 'bomber', 'knife'], at: at(330) },
    { kinds: ['knife', 'jackal'], at: at(560), standing: [standing('sling', 850, 155)] },
    {
      kinds: ['scrapper', 'assassin', 'knife'],
      at: at(960),
      standing: [standing('shield', 1032, 160)],
    },
    {
      kinds: ['shield', 'scrapper', 'jackal', 'assassin'],
      at: at(1380),
      standing: [standing('sling', 1400, 78)],
    },
  ],
  dress: VILLAGE_DRESS,
};
