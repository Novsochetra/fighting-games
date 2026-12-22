import { BANTEAY_SREI_DECKS, BANTEAY_SREI_DRESS } from './banteay-srei-dress.js';
import { BANTEAY_SREI_FX } from './banteay-srei-lights.js';
import { BANTEAY_SREI_RIDES } from './banteay-srei-rides.js';
import { BANTEAY_SREI_SCENES } from './banteay-srei-scenes.js';

// laid wholly from its tile kits; the court stands on the terraces' kit
export const BANTEAY_SREI = {
  folder: 'banteay-srei',
  groundTop: 0,
  crossSection: false,
  layers: [],
  scenes: BANTEAY_SREI_SCENES,
  tileKits: [
    { name: 'bs-moat', rim: 0.3, depthShade: 0.1, depthMax: 0.4, fillCourses: true },
    { name: 'bs-wall', rim: 0.3, depthShade: 0.1, depthMax: 0.4, fillCourses: true },
    { name: 'bs-burn', rim: 0.2, depthShade: 0.12, depthMax: 0.45 },
    { name: 'bs-terrace', rim: 0.35, depthShade: 0.1, depthMax: 0.4, fillCourses: true },
  ],
  backTextures: ['back-hollow', 'back-gallery', 'shaft-terrace'],
  dress: BANTEAY_SREI_DRESS,
  decks: BANTEAY_SREI_DECKS,
  rides: BANTEAY_SREI_RIDES,
  fallingBlocks: { shatter: 'beam-falling', glow: 'halo-fire', warn: 'pool-fire' },
  fx: BANTEAY_SREI_FX,
  poolRipples: true,
  ambient: [],
};
