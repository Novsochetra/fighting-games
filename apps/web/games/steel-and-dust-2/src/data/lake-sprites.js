import { BENG_MEALEA_SPRITES } from './beng-mealea-sprites.js';
import { CROSSING_SPRITES } from './crossing-sprites.js';
import { HEAP_PROP_SPRITES } from './heap-prop-sprites.js';
import { NEAK_PEAN_SPRITES } from './neak-pean-sprites.js';
import { ROAD_PROP_SPRITES } from './road-prop-sprites.js';
import { SAMBOR_LAKE_SPRITES } from './sambor-lake-sprites.js';

// made by tools/tonle_sap_sprites.py; unlike the fx strips these are drawn one pixel to one world
// pixel, like the boats, but for a sheet that says its own `density`, in sheet pixels to a world pixel
export const LAKE_SPRITES = {
  ...ROAD_PROP_SPRITES,
  ...CROSSING_SPRITES,
  ...SAMBOR_LAKE_SPRITES,
  ...BENG_MEALEA_SPRITES,
  ...HEAP_PROP_SPRITES,
  ...NEAK_PEAN_SPRITES,
  pierMarket: {
    file: 'pier-market.png',
    frameWidth: 280,
    frameHeight: 154,
    anchorX: 248,
    anchorY: 72,
    lights: [
      [81, 39],
      [101, 39],
      [124, 39],
      [145, 39],
    ],
  },
  pierForest: {
    file: 'pier-forest.png',
    frameWidth: 274,
    frameHeight: 154,
    anchorX: 59,
    anchorY: 96,
    lights: [
      [156, 48],
      [184, 60],
    ],
    flames: [[156, 52]],
  },
  poolRaft: {
    file: 'pool-raft.png',
    frameWidth: 353,
    frameHeight: 151,
    // its right-hand lantern stands clear of the closing gate's own
    anchorX: 206,
    anchorY: 79,
    lights: [
      [39, 58],
      [331, 58],
    ],
  },
  log: { file: 'log.png', frameWidth: 90, frameHeight: 23, anchorX: 45, anchorY: 17 },
  fence: {
    file: 'fence.png',
    frameWidth: 40,
    frameHeight: 42,
    frames: 3,
    anchorX: 20,
    anchorY: 41,
  },
  breakables: {
    file: 'breakables.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 8,
    anchorX: 24,
    anchorY: 29,
  },
  planks: {
    file: 'planks.png',
    frameWidth: 66,
    frameHeight: 87,
    frames: 3,
    anchorX: 33,
    anchorY: 8,
  },
  gyro: { file: 'gyro.png', frameWidth: 79, frameHeight: 72, frames: 3, anchorX: 39, anchorY: 34 },
  // its body was painted 3 px further along its cell than the whole one's: anchored by its body,
  // the machine stays put when the first blow lands
  gyroHit: {
    file: 'gyro-hit.png',
    frameWidth: 79,
    frameHeight: 72,
    frames: 3,
    anchorX: 42,
    anchorY: 34,
  },
  bomb: { file: 'bomb.png', frameWidth: 15, frameHeight: 17, anchorX: 7, anchorY: 9 },
  blast: {
    file: 'blast.png',
    frameWidth: 56,
    frameHeight: 52,
    frames: 6,
    anchorX: 28,
    anchorY: 30,
  },
  fire: { file: 'fire.png', frameWidth: 30, frameHeight: 32, frames: 4, anchorX: 15, anchorY: 31 },
  rings: {
    file: 'rings.png',
    frameWidth: 58,
    frameHeight: 20,
    frames: 3,
    anchorX: 29,
    anchorY: 10,
  },
  spray: { file: 'spray.png', frameWidth: 58, frameHeight: 22, anchorX: 52, anchorY: 18 },
  wake: { file: 'wake.png', frameWidth: 121, frameHeight: 17, anchorX: 119, anchorY: 12 },
  egret: {
    file: 'egret.png',
    frameWidth: 23,
    frameHeight: 22,
    frames: 4,
    anchorX: 11,
    anchorY: 11,
  },
  fish: { file: 'fish.png', frameWidth: 26, frameHeight: 27, frames: 4, anchorX: 13, anchorY: 25 },
  waterBlast: {
    file: 'water-blast.png',
    frameWidth: 48,
    frameHeight: 68,
    frames: 6,
    anchorX: 24,
    anchorY: 62,
  },
  // light painted on black
  bombRing: {
    file: 'bomb-ring.png',
    frameWidth: 34,
    frameHeight: 34,
    frames: 3,
    anchorX: 17,
    anchorY: 17,
  },
  torch: { file: 'torch.png', frameWidth: 16, frameHeight: 22, frames: 4, anchorX: 8, anchorY: 21 },
};

// the sheets a road's jars, stakes and planks are drawn from: the lake's, or a road's own in the
// same frames, named by its mission's `lakeProps`
export const LAKE_PROP_SETS = {
  lake: { breakables: 'breakables', fence: 'fence', planks: 'planks' },
  kulen: { breakables: 'kulenBreakables', fence: 'kulenFence', planks: 'kulenPlanks' },
  kohKer: { breakables: 'kkBreakables', fence: 'fence', planks: 'planks' },
  bokor: { breakables: 'bokorBreakables', fence: 'kulenFence', planks: 'kulenPlanks' },
  kohRong: { breakables: 'krBreakables', fence: 'fence', planks: 'planks' },
  taProhm: { breakables: 'tpBreakables', fence: 'tpFence', planks: 'planks' },
  phnomDa: { breakables: 'pdBreakables', fence: 'pdFence', planks: 'pdBridge' },
  sambor: { breakables: 'spBreakables', fence: 'spFence', planks: 'spPlanks' },
  bengMealea: {
    breakables: 'bmBreakables',
    stores: 'bmStores',
    fence: 'bmThornFence',
    planks: 'bmOldSpan',
  },
  neakPean: { breakables: 'npBreakables', fence: 'npFence', planks: 'npPlanks' },
};
