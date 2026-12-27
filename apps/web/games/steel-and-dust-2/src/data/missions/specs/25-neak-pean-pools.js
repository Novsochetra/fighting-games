import { surfaceIn } from '../ambushes.js';
import { POOLS_EXIT, POOLS_EXIT_DRESS } from './25-neak-pean-exits.js';
import { gridOf } from './25-neak-pean-grid.js';
import { POOLS_DRESS, POOLS_FLOATS } from './25-neak-pean-pools-dress.js';
import { FULL, POOLS_GROUND, POOLS_HOLLOWS, POOLS_PLATFORMS } from './25-neak-pean-pools-ground.js';
import { cover, hide } from './25-neak-pean-tells.js';

const { at } = gridOf(0);

// under all the pools lies the lake's water
const LAKE_LEVEL = -12;
// how high the emptied pool fills again once the raiders on its bed are beaten
const REFILLED = 40;

export const FOUR_POOLS = {
  label: 'The Four Pools',
  scene: 'pools',
  screens: 3,
  keepsIn: [60, 60],
  tiles: 'np-pools',
  ambience: { water: 0.5, insects: 0.16, frogs: 0.07 },
  ground: POOLS_GROUND,
  flood: {
    look: 'pools',
    // the lake steps down from the causeway's water at a weir, and runs level into the vault
    still: true,
    levels: [LAKE_LEVEL, LAKE_LEVEL, LAKE_LEVEL, LAKE_LEVEL],
    basins: [
      [at(12), at(23), FULL],
      [at(28), at(41), [null, null, REFILLED, REFILLED], { pace: 0.2 }],
      [at(45), at(58), FULL],
    ],
    // small fish that come in with the water, and are seen only once it stands over them
    drowned: {
      shoals: [{ x: [512, 580], y: 162, count: 4, ticks: 620, start: 90, within: [498, 625] }],
    },
    floats: POOLS_FLOATS,
  },
  hollows: POOLS_HOLLOWS,
  platforms: POOLS_PLATFORMS,
  // the second stands on the bed clear of the step, so that the water that comes back lies all round it,
  // its full basket in the open between the bridge's legs
  covers: [cover(at(10), 'poolSilt'), cover(at(34) - 4, 'poolLow')],
  // on the level floor under the giant's root, by its candles
  crate: at(-3),
  breakables: [
    [at(2), 'sack'],
    [at(27) + 6, 'jar'],
    [at(39), 'basket'],
    [at(42), 'crate'],
  ],
  waves: [
    { ...surfaceIn(['diver', 'poler', 'diver'], [at(21), at(12) + 8]), at: at(10) },
    // a diver left behind by the water lies low in the silt
    { ...hide(['diver', 'oarsman', 'bomber', 'poler'], at(34) - 4), at: at(31) },
    // called on the second lotus, so he meets them on the kerb: neither over the pool nor at the wall,
    // and the pool stays full, which would run dry for a wave called over its bed. Two come up behind
    // him out of the lotus water, two through their camp
    {
      ...surfaceIn(['diver', 'oarsman', 'diver', 'prow'], [at(51) + 8, at(56)]),
      from: 'right',
      at: at(53),
    },
  ],
  exit: POOLS_EXIT,
  dress: [...POOLS_DRESS, ...POOLS_EXIT_DRESS],
};
