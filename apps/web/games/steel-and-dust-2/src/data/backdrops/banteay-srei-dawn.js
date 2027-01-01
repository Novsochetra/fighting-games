import { COURT_FX } from './banteay-srei-dawn-air-court.js';
import { HALL_FX } from './banteay-srei-dawn-air-hall.js';
import { PLATFORM_FX } from './banteay-srei-dawn-air-platform.js';
import { ROAD_FX } from './banteay-srei-dawn-air-road.js';
import { MOAT_FX } from './banteay-srei-dawn-air-moat.js';
import { WAY_FX } from './banteay-srei-dawn-air-way.js';
import { BANTEAY_SREI_DAWN_DRESS } from './banteay-srei-dawn-dress.js';
import { BANTEAY_SREI_DAWN_KITS } from './banteay-srei-dawn-kits.js';
import { SD_FALL } from './banteay-srei-dawn-fall.js';
import { SD_HOIST } from './banteay-srei-dawn-hoist.js';
import { COURT_SCENE } from './banteay-srei-dawn-scene-court.js';
import { HALL_SCENE } from './banteay-srei-dawn-scene-hall.js';
import { MOAT_SCENE } from './banteay-srei-dawn-scene-moat.js';
import { PLATFORM_SCENE } from './banteay-srei-dawn-scene-platform.js';
import { ROAD_SCENE } from './banteay-srei-dawn-scene-road.js';
import { WAY_SCENE } from './banteay-srei-dawn-scene-way.js';
import { SD_WELL } from './banteay-srei-dawn-well.js';

export const BANTEAY_SREI_DAWN = {
  folder: 'banteay-srei-dawn',
  groundTop: 0,
  crossSection: false,
  flood: true,
  clearWater: true,
  layers: [],
  scenes: {
    road: ROAD_SCENE,
    way: WAY_SCENE,
    moat: MOAT_SCENE,
    court: COURT_SCENE,
    hall: HALL_SCENE,
    plat: PLATFORM_SCENE,
  },
  tileKits: BANTEAY_SREI_DAWN_KITS,
  dress: BANTEAY_SREI_DAWN_DRESS,
  rides: { sdHoist: SD_HOIST, sdFall: SD_FALL, sdWell: SD_WELL },
  fx: [...new Set([...ROAD_FX, ...WAY_FX, ...MOAT_FX, ...COURT_FX, ...HALL_FX, ...PLATFORM_FX])],
  floodLooks: ['moat', 'hall'],
  // each as wide as its name says; `walk` is the surface's row in the picture
  decks: {
    sdBench64: { file: 'decks/sdBench64', walk: 1 },
    sdPorch172: { file: 'decks/sdPorch172', walk: 1 },
    sdStack48: { file: 'decks/sdStack48', walk: 1 },
    sdStack40: { file: 'decks/sdStack40', walk: 1 },
    sdDrainWalk172: { file: 'decks/sdDrainWalk172', walk: 1 },
    sdSluiceDeck132: { file: 'decks/sdSluiceDeck132', walk: 1 },
    sdWayStage91: { file: 'dress/way-stage', walk: 0 },
    sdWayBoat126: { file: 'dress/way-boat', walk: 13 },
    sdDugout106: { file: 'dress/moat-dugout', walk: 9 },
    sdRaft107: { file: 'dress/moat-raft', walk: 3 },
    sdLongBoat224: { file: 'dress/moat-long-boat', walk: 36 },
    sdJetty97: { file: 'dress/moat-jetty', walk: 3 },
    sdHallRaft74: { file: 'dress/hall-raft', walk: 2 },
    sdPlatSlab96: { file: 'dress/plat-slab', walk: 4 },
    sdPlatSlab96Left1: { file: 'dress/plat-slab-left-1', walk: 8 },
    sdPlatSlab96Left2: { file: 'dress/plat-slab-left-2', walk: 12 },
    sdPlatSlab96Right1: { file: 'dress/plat-slab-right-1', walk: 8 },
    sdPlatSlab96Right2: { file: 'dress/plat-slab-right-2', walk: 12 },
    sdPier255: { file: 'dress/moat-pier', walk: 30 },
  },
  poolRipples: true,
  ambient: [],
};
