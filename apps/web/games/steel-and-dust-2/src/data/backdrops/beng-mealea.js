import { CAUSEWAY_AIR } from './beng-mealea-causeway-air.js';
import { CAUSEWAY_SCENE } from './beng-mealea-causeway-scene.js';
import { CROSSING_AIR } from './beng-mealea-crossing-air.js';
import { CROSSING_SCENE } from './beng-mealea-crossing-scene.js';
import { FIELD_AIR } from './beng-mealea-field-air.js';
import { FIELD_SCENE } from './beng-mealea-field-scene.js';
import { BENG_MEALEA_KITS } from './beng-mealea-kits.js';
import { PASSAGES_AIR } from './beng-mealea-passages-air.js';
import { PASSAGES_SCENE } from './beng-mealea-passages-scene.js';
import { BENG_MEALEA_PIECES } from './beng-mealea-pieces.js';
import { BENG_MEALEA_RIDES } from './beng-mealea-rides.js';
import { ROOFS_AIR } from './beng-mealea-roofs-air.js';
import { ROOFS_SCENE } from './beng-mealea-roofs-scene.js';
import { SANCTUARY_AIR } from './beng-mealea-sanctuary-air.js';
import { SANCTUARY_SCENE } from './beng-mealea-sanctuary-scene.js';

export const BENG_MEALEA = {
  folder: 'beng-mealea',
  groundTop: 0,
  crossSection: false,
  layers: [],
  scenes: {
    causeway: { ...CAUSEWAY_SCENE, ambient: CAUSEWAY_AIR },
    crossing: { ...CROSSING_SCENE, ambient: CROSSING_AIR },
    field: { ...FIELD_SCENE, ambient: FIELD_AIR },
    roofs: { ...ROOFS_SCENE, ambient: ROOFS_AIR },
    passages: { ...PASSAGES_SCENE, ambient: PASSAGES_AIR },
    sanctuary: { ...SANCTUARY_SCENE, ambient: SANCTUARY_AIR },
  },
  tileKits: BENG_MEALEA_KITS,
  ...BENG_MEALEA_PIECES,
  rides: BENG_MEALEA_RIDES,
  fallingBlocks: {
    hanger: 'pass-held',
    open: 'pass-held-roots',
    block: 'pass-landed',
    // the lamp the roots hold it by stays on it that many rows down
    blockLit: [
      [12, 'pass-landed-lit'],
      [34, 'pass-landed-dim'],
    ],
    shatter: 'stone-loose',
    prop: 'pass-prop',
    propFallen: 'pass-prop-down',
    propStone: 'pass-prop-stone',
  },
  lake: true,
  poolRipples: true,
  ambient: [],
};
