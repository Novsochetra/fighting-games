import { designOf } from './13-tonle-sap-design.js';

const { at, floors, hollows, gaps, highWays, boards, standing } = designOf(-8);

const GROUND = [
  // down the village's bank to the water
  [-80, 160],
  [-48, 176],
  // the long raft, the high raft and the barge
  [224, 184],
  [360, 176],
  // the noodle boat, and the raft of the broken plate
  [700, 192],
  [860, 176],
];

const PAINTED = [
  [-16, 224, 176],
  [240, 352, 184],
  [352, 704, 176],
  [704, 864, 192],
  [864, 1216, 176],
];

const HIGH_WAYS = [
  // the heap of goods, and the stall's awning over it
  [146, 16, 139],
  [160, 32, 128],
  [188, 16, 136],
  [16, 96, 103],
  // the high raft, and the barge's upper floor to both sides of its hole
  [248, 112, 122],
  [368, 208, 112],
  [608, 80, 112],
  // the noodle boat's roof
  [724, 80, 148],
];

export const FLOATING_MARKET = {
  label: 'Floating Market',
  scene: 'market',
  screens: 2.75,
  tiles: 'ts-bank',
  ground: floors({ from: -150, to: 1206, row: 144 }, GROUND),
  hollows: hollows(PAINTED),
  moats: gaps([
    [224, 248],
    [852, 866],
  ]),
  platforms: [...boards([[249, 112, 182]]), ...highWays(HIGH_WAYS)],
  crateAt: at(508),
  breakables: [
    [at(330), 'basket'],
    [at(648), 'jar'],
    [at(1000), 'crate'],
  ],
  waves: [
    { kinds: ['knife', 'jackal', 'assassin'], at: at(104), standing: [standing('sling', 60, 103)] },
    { kinds: ['shield', 'scrapper'], at: at(330), standing: [standing('bomber', 470, 112)] },
    {
      kinds: ['assassin', 'knife', 'jackal'],
      at: at(560),
      standing: [standing('sling', 650, 112)],
    },
    {
      kinds: ['shield', 'scrapper', 'bomber', 'assassin'],
      at: at(900),
      standing: [standing('sling', 764, 148)],
    },
  ],
};
