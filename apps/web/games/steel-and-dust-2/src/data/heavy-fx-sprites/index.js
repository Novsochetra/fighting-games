import { ANGKOR_HEAVY_FX_SPRITES } from './angkor.js';
import { ANTLER_HEAVY_FX_SPRITES } from './antler.js';
import { BLUE_HEAVY_FX_SPRITES } from './blue.js';
import { BOKATOR_HEAVY_FX_SPRITES } from './bokator.js';
import { BREAKSPIN_HEAVY_FX_SPRITES } from './breakspin.js';
import { EMBER_HEAVY_FX_SPRITES } from './ember.js';
import { FIREFLY_HEAVY_FX_SPRITES } from './firefly.js';
import { MOSS_HEAVY_FX_SPRITES } from './moss.js';
import { REDSTORM_HEAVY_FX_SPRITES } from './redstorm.js';
import { THUNDERMASTER_HEAVY_FX_SPRITES } from './thundermaster.js';
import { BLUETIGER_HEAVY_FX_SPRITES } from './bluetiger.js';
import { NIGHTVIPER_HEAVY_FX_SPRITES } from './nightviper.js';
import { BLOSSOMRONIN_HEAVY_FX_SPRITES } from './blossomronin.js';

// every Shade's heavy strips, joined to FX_SPRITES so bursts can play them
export const HEAVY_FX_SPRITES = {
  ...MOSS_HEAVY_FX_SPRITES,
  ...FIREFLY_HEAVY_FX_SPRITES,
  ...ANTLER_HEAVY_FX_SPRITES,
  ...BLUE_HEAVY_FX_SPRITES,
  ...EMBER_HEAVY_FX_SPRITES,
  ...BOKATOR_HEAVY_FX_SPRITES,
  ...ANGKOR_HEAVY_FX_SPRITES,
  ...BREAKSPIN_HEAVY_FX_SPRITES,
  ...REDSTORM_HEAVY_FX_SPRITES,
  ...THUNDERMASTER_HEAVY_FX_SPRITES,
  ...BLUETIGER_HEAVY_FX_SPRITES,
  ...NIGHTVIPER_HEAVY_FX_SPRITES,
  ...BLOSSOMRONIN_HEAVY_FX_SPRITES,
};
