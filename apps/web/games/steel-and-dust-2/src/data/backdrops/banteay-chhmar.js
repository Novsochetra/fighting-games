import { picturesOf } from './banteay-chhmar-air-make.js';
import { BARAY_AIR } from './banteay-chhmar-air-baray.js';
import { CAUSEWAY_AIR } from './banteay-chhmar-air-causeway.js';
import { GALLERY_AIR } from './banteay-chhmar-air-gallery.js';
import { HEART_AIR } from './banteay-chhmar-air-heart.js';
import { MOAT_AIR } from './banteay-chhmar-air-moat.js';
import { SANCTUARY_AIR } from './banteay-chhmar-air-sanctuary.js';
import { YARD_AIR } from './banteay-chhmar-air-yard.js';
import { BANTEAY_CHHMAR_DECKS } from './banteay-chhmar-decks.js';
import { BANTEAY_CHHMAR_DRESS } from './banteay-chhmar-dress.js';
import { BANTEAY_CHHMAR_DROWNED } from './banteay-chhmar-drowned.js';
import { BANTEAY_CHHMAR_ECLIPSE } from './banteay-chhmar-eclipse.js';
import { BC_INCLINE } from './banteay-chhmar-incline.js';
import { BANTEAY_CHHMAR_BACK_TEXTURES, BANTEAY_CHHMAR_KITS } from './banteay-chhmar-kits.js';
import { BC_ROPEWAY } from './banteay-chhmar-ropeway.js';
import { BANTEAY_CHHMAR_SCENES } from './banteay-chhmar-scenes.js';

// `ambient`, what moves in a zone's air; `behind`, what moves just behind a layer of its scene, by
// the layer's name; and in the boss's zone what comes once he is down, `afterBoss`
const AIR = {
  baray: BARAY_AIR,
  causeway: CAUSEWAY_AIR,
  moat: MOAT_AIR,
  gallery: GALLERY_AIR,
  yard: YARD_AIR,
  heart: HEART_AIR,
  sanctuary: SANCTUARY_AIR,
};

const withAir = ([name, scene]) => {
  const { ambient, behind = {}, afterBoss } = AIR[name];
  const layers = scene.layers.map((layer) =>
    behind[layer.name] ? { ...layer, airBehind: behind[layer.name] } : layer,
  );

  return [
    name,
    {
      ...scene,
      layers,
      ambient: [...scene.ambient, ...ambient],
      ...(afterBoss && { afterBoss }),
    },
  ];
};

const FX = new Set(Object.values(AIR).flatMap(picturesOf));

export const BANTEAY_CHHMAR = {
  folder: 'banteay-chhmar',
  groundTop: 0,
  crossSection: false,
  // jade pools, the moat and the temple's mirrors are one clear water, each zone's in its own light;
  // the causeway's is the plain one
  flood: true,
  clearWater: true,
  floodLooks: ['baray', 'moat', 'gallery', 'yard', 'heart'],
  drowned: BANTEAY_CHHMAR_DROWNED,
  layers: [],
  scenes: Object.fromEntries(Object.entries(BANTEAY_CHHMAR_SCENES).map(withAir)),
  tileKits: BANTEAY_CHHMAR_KITS,
  backTextures: BANTEAY_CHHMAR_BACK_TEXTURES,
  dress: BANTEAY_CHHMAR_DRESS,
  decks: BANTEAY_CHHMAR_DECKS,
  rides: { bcRopeway: BC_ROPEWAY, bcIncline: BC_INCLINE },
  fx: [...FX],
  poolRipples: true,
  ambient: [],
  ...BANTEAY_CHHMAR_ECLIPSE,
};
