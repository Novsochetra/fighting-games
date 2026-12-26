import { NEAK_PEAN_AIR } from './neak-pean-air.js';
import { NEAK_PEAN_DECKS } from './neak-pean-decks.js';
import { NEAK_PEAN_DRESS } from './neak-pean-dress.js';
import { NEAK_PEAN_DROWNED } from './neak-pean-drowned.js';
import { NEAK_PEAN_FX } from './neak-pean-fx.js';
import { NP_HOIST } from './neak-pean-hoist.js';
import { NEAK_PEAN_BACK_TEXTURES, NEAK_PEAN_KITS } from './neak-pean-kits.js';
import { withLife } from './neak-pean-life.js';
import { NEAK_PEAN_SCENES } from './neak-pean-scenes.js';
import { NP_WELL } from './neak-pean-well.js';

const withAir = ([name, scene]) => {
  const { ambient, afterBoss } = NEAK_PEAN_AIR[name];

  return [
    name,
    withLife(name, {
      ...scene,
      ambient: [...scene.ambient, ...ambient],
      ...(afterBoss && { afterBoss }),
    }),
  ];
};

const FX = new Set([...NEAK_PEAN_FX, ...Object.values(NEAK_PEAN_AIR).flatMap(({ fx = [] }) => fx)]);

export const NEAK_PEAN = {
  folder: 'neak-pean',
  groundTop: 0,
  crossSection: false,
  // the lake, the pools and the drain are all one water, laid from the flood's sheets
  flood: true,
  // it is seen into, and each zone's has a light of its own; the causeway's is the plain one
  clearWater: true,
  floodLooks: ['edge', 'gallop', 'pools', 'conduit', 'well', 'island'],
  drowned: NEAK_PEAN_DROWNED,
  layers: [],
  scenes: Object.fromEntries(Object.entries(NEAK_PEAN_SCENES).map(withAir)),
  tileKits: NEAK_PEAN_KITS,
  backTextures: NEAK_PEAN_BACK_TEXTURES,
  dress: NEAK_PEAN_DRESS,
  decks: NEAK_PEAN_DECKS,
  rides: { npHoist: NP_HOIST, npWell: NP_WELL },
  fx: [...FX],
  poolRipples: true,
  ambient: [],
};
