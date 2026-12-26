import { loops, movers } from './neak-pean-air-kit.js';
import { litter, shine } from './neak-pean-air-life.js';

// the shared life of the pools and the conduit

export const POOLS_LIFE = {
  layers: {
    'pool-mid': {
      stir: [
        [76, 0, 32, 30],
        [130, 0, 34, 30],
        [222, 8, 38, 20],
        [282, 18, 40, 28],
        [350, 18, 22, 20],
        [612, 8, 22, 22],
        [656, 8, 34, 34],
      ],
    },
    // the giant's two boughs, and the sanctuary's two trees
    'pool-stand': {
      stir: [
        [122, 0, 70, 48],
        [318, 0, 84, 48],
        [1096, 32, 56, 36],
        [1022, 57, 32, 26],
      ],
    },
    // here and there along the roof
    'pool-canopy': {
      stir: [
        [64, 0, 84, 40],
        [300, 0, 84, 46],
        [334, 38, 130, 26],
        [520, 0, 84, 46],
        [712, 0, 130, 60],
        [900, 0, 84, 46],
        [1030, 0, 84, 40],
        [1560, 0, 84, 40],
        [1734, 0, 84, 46],
      ],
    },
  },
  // leaves that come down on the two full pools and lie on them
  ambient: [
    movers(
      'road',
      litter([204, 312], [34, 137], { kind: 'turn-fig', count: 2, floats: 12, start: 40 }),
      litter([744, 892], [30, 137], { kind: 'turn-dry', count: 1, floats: -14, start: 210 }),
    ),
  ],
};

export const CONDUIT_LIFE = {
  // what falls through the hole over the roots lies on the basin, and the two torches break on the
  // drain's water under the road
  ambient: [
    loops('front', shine(158, 198), shine(984, 198, { phase: 17 })),
    movers(
      'road',
      litter([618, 676], [12, 141], { kind: 'petal', count: 2, floats: 10, start: 90 }),
    ),
  ],
};
