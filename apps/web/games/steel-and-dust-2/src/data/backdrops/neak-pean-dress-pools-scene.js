import { still } from './neak-pean-dress-make.js';

// the pools' own far sides, the vault's inside and the holy heads, each a picture as wide as
// the place it stands in
const WALLS = `pool-wall-full pool-wall-dry pool-wall-deep pool-elephant pool-lion pool-horse
  pool-way-blocks pool-way-corner pool-ox pool-lotus-fallen-a pool-lotus-fallen-b
  pool-drum pool-lotus-stone pool-lintel pool-squirrel`;

const SWING = [0, 1, 2, 3, 4, 4, 3, 2, 1, 0];

export const NEAK_PEAN_POOLS_SCENE_DRESS = {
  ...still(WALLS),
  // from the screen's top row to its last
  ...still('pool-stone', { sink: 32 }),
  // its roots go down over the wall it stands on
  ...still('pool-fig', { sink: 87 }),
  // two candles on the ledge inside
  ...still('pool-vault', {
    lit: [
      [41, 57],
      [46, 55],
    ],
  }),
  // the dredgers' stores, a raider behind each
  ...still('pool-silt-cover pool-silt-low', { sink: 1 }),
  // the dredging arm's bucket, on its rope
  'pool-bucket': {
    file: 'dress/pool-bucket-2',
    frames: SWING.map((beat) => `dress/pool-bucket-${beat}`),
    period: 14,
  },
};
