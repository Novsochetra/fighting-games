import { BANTEAY_CHHMAR_SPRITES } from './banteay-chhmar-sprites.js';
import { BENG_MEALEA_SPRITES } from './beng-mealea-sprites.js';
import { CROSSING_SPRITES } from './crossing-sprites.js';
import { HEAP_PROP_SPRITES } from './heap-prop-sprites.js';
import { NEAK_PEAN_SPRITES } from './neak-pean-sprites.js';
import { PHNOM_BANAN_SPRITES } from './phnom-banan-sprites.js';
import { ROAD_PROP_SPRITES } from './road-prop-sprites.js';
import { SAMBOR_LAKE_SPRITES } from './sambor-lake-sprites.js';
import { TONLE_SAP_SPRITES } from './tonle-sap-sprites.js';

// made by tools/tonle_sap_sprites.py; unlike the fx strips these are drawn one pixel to one world
// pixel, like the boats, but for a sheet that says its own `density`, in sheet pixels to a world pixel
export const LAKE_SPRITES = {
  ...ROAD_PROP_SPRITES,
  ...CROSSING_SPRITES,
  ...SAMBOR_LAKE_SPRITES,
  ...BENG_MEALEA_SPRITES,
  ...HEAP_PROP_SPRITES,
  ...NEAK_PEAN_SPRITES,
  ...BANTEAY_CHHMAR_SPRITES,
  ...PHNOM_BANAN_SPRITES,
  ...TONLE_SAP_SPRITES,
  torch: { file: 'torch.png', frameWidth: 16, frameHeight: 22, frames: 4, anchorX: 8, anchorY: 21 },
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
};
