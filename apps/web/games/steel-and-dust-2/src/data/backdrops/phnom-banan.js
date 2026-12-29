import { behindLayers } from './phnom-banan-air-behind.js';
import { BRIDGE_AIR } from './phnom-banan-air-bridge.js';
import { DEEP_AIR } from './phnom-banan-air-deep.js';
import { RIVER_AIR } from './phnom-banan-air-river.js';
import { SHRINE_AIR } from './phnom-banan-air-shrine.js';
import { STAIR_AIR } from './phnom-banan-air-stair.js';
import { TOWERS_AIR } from './phnom-banan-air-towers.js';
import { PHNOM_BANAN_DECKS } from './phnom-banan-decks.js';
import { withDoorLight } from './phnom-banan-door.js';
import { PHNOM_BANAN_DRESS } from './phnom-banan-dress.js';
import { PB_FALL } from './phnom-banan-fall.js';
import {
  PHNOM_BANAN_DROWNED,
  PHNOM_BANAN_FALLING_BLOCKS,
  PHNOM_BANAN_FLOOD_LOOKS,
  PHNOM_BANAN_FX,
} from './phnom-banan-fx.js';
import { PHNOM_BANAN_STREAM } from './phnom-banan-stream.js';
import { PB_HOIST } from './phnom-banan-hoist.js';
import { PHNOM_BANAN_BACK_TEXTURES, PHNOM_BANAN_KITS } from './phnom-banan-kits.js';
import { BRIDGE_SCENE } from './phnom-banan-scene-bridge.js';
import { DEEP_SCENE } from './phnom-banan-scene-deep.js';
import { RIVER_SCENE } from './phnom-banan-scene-river.js';
import { SHRINE_SCENE } from './phnom-banan-scene-shrine.js';
import { STAIR_SCENE } from './phnom-banan-scene-stair.js';
import { TOWERS_SCENE } from './phnom-banan-scene-towers.js';

const PLACES = {
  river: [RIVER_SCENE, RIVER_AIR],
  bridge: [BRIDGE_SCENE, BRIDGE_AIR],
  stair: [STAIR_SCENE, STAIR_AIR],
  shrine: [SHRINE_SCENE, SHRINE_AIR],
  deep: [DEEP_SCENE, DEEP_AIR],
  towers: [TOWERS_SCENE, withDoorLight(TOWERS_AIR)],
};

// a scene file says what is painted, its air file what moves there
const withAir = ([name, [scene, { ambient, behind, phaseTwo, afterBoss }]]) => [
  name,
  {
    ...scene,
    layers: behindLayers(scene.layers, behind),
    ambient: [...(scene.ambient ?? []), ...ambient],
    ...(phaseTwo && { phaseTwo }),
    ...(afterBoss && { afterBoss }),
  },
];

const FX = new Set([...PHNOM_BANAN_FX, ...Object.values(PLACES).flatMap(([, { fx = [] }]) => fx)]);

export const PHNOM_BANAN = {
  folder: 'phnom-banan',
  groundTop: 0,
  crossSection: false,
  // the Sangker, the rimstone basins and the river under the hill are all water one sees into
  flood: true,
  clearWater: true,
  floodLooks: PHNOM_BANAN_FLOOD_LOOKS,
  drowned: PHNOM_BANAN_DROWNED,
  fallingBlocks: PHNOM_BANAN_FALLING_BLOCKS,
  layers: [],
  scenes: Object.fromEntries(Object.entries(PLACES).map(withAir)),
  tileKits: PHNOM_BANAN_KITS,
  backTextures: PHNOM_BANAN_BACK_TEXTURES,
  dress: PHNOM_BANAN_DRESS,
  decks: PHNOM_BANAN_DECKS,
  rides: { pbFall: PB_FALL, pbHoist: PB_HOIST },
  fx: [...FX],
  batStream: PHNOM_BANAN_STREAM,
  poolRipples: true,
  ambient: [],
};
