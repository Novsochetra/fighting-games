import { animated, beats, frames } from './sambor-prei-kuk-dress-kit.js';

const ON_THIN_SHADOW = { sink: 2 };

// everything that burns; its glow is laid by the zone's air (sambor-prei-kuk-lamps.js)
export const BURNING_PIECES = {
  torch: animated(frames('torch', 4), 6, ON_THIN_SHADOW),
  brazier: animated(frames('brazier', 4), 6, ON_THIN_SHADOW),
  candles: animated(frames('candles', 3), 9, ON_THIN_SHADOW),
  candle: animated(frames('candle', 3), 9, ON_THIN_SHADOW),
  'fi-candles': animated(frames('fi-candles', 4), 9, { sink: 3 }),
  'raft-niche': animated(frames('raft-niche', 3), 9),
  'oil-lamp': animated(frames('oil-lamp', 3), 8, ON_THIN_SHADOW),
  // hung with `'hang'` or at a height, swinging on its rope there and back
  lantern: animated(frames('lantern', 6), 16),
  // under the raiders' pot
  'dig-embers': animated(frames('dig-embers', 4), 11, { sink: 3 }),
  'lantern-post': animated(frames('lantern-post', 6), 16, ON_THIN_SHADOW),
};

export const LIVING_PIECES = {
  'dove-tell': animated(['dove-0', 'dove-1'], 6),
  'dove-flight': animated(['dove-2', 'dove-3', 'dove-4', 'dove-3'], 4),
  dove: animated(beats('dove', '000100005000'), 26),
  'dove-off': animated(['dove-2', 'dove-3', 'dove-4', 'dove-3'], 4, {
    flies: { dx: 1.3, dy: -0.9, ticks: 170 },
  }),
  'hornbill-sit': animated(beats('hornbill-sit', '00010000'), 34),
  // a head turn, a preen and a step every few seconds, never still for long
  egret: animated(beats('egret', '0010220100'), 16),
  // it wades where the leaning wall will land, and is off before it is under it
  'egret-wary': animated([...beats('egret-wade', '0010220100'), ...frames('egret-off', 5)], 5, {
    flees: { rests: 10, restPeriod: 16, wings: 4, speed: 2.4, rise: 2.8 },
  }),
  // a size down, on what stands in the moat as the rafts go by
  'egret-small': animated(beats('egret-small', '0010220100'), 16),
  'kingfisher-small': animated(beats('kingfisher-small', '00001000'), 30),
  // a big barb out of the moat every six seconds
  'raft-leap': animated(beats('raft-leap', `${'0'.repeat(42)}123456789`), 7),
  'bee-eater': animated(beats('bee-eater', '000100'), 32),
  squirrel: animated(beats('squirrel', '010100200101'), 14, { sink: 1 }),
  // runs off as a hero comes near
  'squirrel-run': { file: 'dress/squirrel-3', bolts: true, sink: 1 },
  'dig-rat': { file: 'dress/dig-rat', bolts: true },
  gecko: animated(beats('gecko', '000010000200'), 24),
  // by the lump of the old footing that drops: up out of its way in two runs as it comes loose
  'gecko-wary': animated(beats('gecko', '000010000200'), 24, {
    darts: {
      ...{ near: 8, after: 34 },
      spurts: [
        { rise: 9, ticks: 5, rest: 14 },
        { rise: 13, ticks: 7, rest: 0 },
      ],
    },
  }),
  // a moon moth on the Dig's covers, and one asleep under the Gallery's ledge
  'moth-tell': animated(['dig-moth-0', 'dig-moth-1'], 6),
  'moth-flight': animated(beats('dig-moth', '2020202'), 4),
  'dig-bat': animated(beats('dig-bat', '000000100000020000'), 22),
  frog: animated(beats('frog', '01010100020101'), 18, { sink: 1 }),
  hare: animated(beats('hare', '00000100011000'), 22, { sink: 1 }),
  snake: animated(beats('snake', '00000100'), 26),
  butterfly: animated(beats('butterfly', '0121'), 5),
  'butterfly-pale': animated(beats('butterfly-pale', '0121'), 6),
  dragonfly: animated(beats('dragonfly', '01'), 3, { hover: { reach: [6, 3], period: 150 } }),
  // a size down and duller, over the seep under the plinth of the fig tower
  'fi-dragonfly': animated(beats('fi-dragonfly', '01'), 3, {
    hover: { reach: [6, 3], period: 170 },
  }),
  'dragonfly-wary': animated(beats('dragonfly', '0101'), 3, {
    hover: { reach: [6, 3], period: 150 },
    flees: { rests: 2, restPeriod: 3, speed: 1.6, rise: 3.4 },
  }),
  ants: animated(frames('ants', 4), 7, { sink: 5 }),
  // round the wild comb under the forest's tunnel deck
  'fo-bees': animated(frames('fo-bees', 8), 5),
};
