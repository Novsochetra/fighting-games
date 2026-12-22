import { PHNOM_DA_AIR } from './phnom-da-air.js';
import { PHNOM_DA_COURT_DRESS } from './phnom-da-dress-court.js';
import { PHNOM_DA_CAVE_DRESS } from './phnom-da-dress-cave.js';
import { PHNOM_DA_CUT_DRESS } from './phnom-da-dress-cut.js';
import { PHNOM_DA_FIELDS_DECKS, PHNOM_DA_FIELDS_DRESS } from './phnom-da-dress-fields.js';
import { PHNOM_DA_CANAL_DECKS, PHNOM_DA_CANAL_DRESS } from './phnom-da-dress-canal.js';
import { PHNOM_DA_HILL_DECKS, PHNOM_DA_HILL_DRESS } from './phnom-da-dress-hill.js';
import { PHNOM_DA_TERRACES_DECKS, PHNOM_DA_TERRACES_DRESS } from './phnom-da-dress-terraces.js';
import { PHNOM_DA_VILLAGE_DECKS, PHNOM_DA_VILLAGE_DRESS } from './phnom-da-dress-village.js';
import { PHNOM_DA_WATER_DECKS, PHNOM_DA_WATER_DRESS } from './phnom-da-dress-water.js';
import { PHNOM_DA_FX } from './phnom-da-fx.js';
import { PHNOM_DA_KITS } from './phnom-da-kits.js';
import { PHNOM_DA_RIDES, PHNOM_DA_RIDE_DRESS } from './phnom-da-rides.js';
import { PHNOM_DA_HILL_SCENES } from './phnom-da-scenes-hill.js';
import { PHNOM_DA_WATER_SCENES } from './phnom-da-scenes-water.js';

const SCENES = { ...PHNOM_DA_WATER_SCENES, ...PHNOM_DA_HILL_SCENES };

const withAir = ([name, scene]) => {
  const { ambient, phaseTwo, afterBoss } = PHNOM_DA_AIR[name];

  return [
    name,
    {
      ...scene,
      ambient: [...scene.ambient, ...ambient],
      ...(phaseTwo && { phaseTwo }),
      ...(afterBoss && { afterBoss }),
    },
  ];
};

const FX = new Set([...PHNOM_DA_FX, ...Object.values(PHNOM_DA_AIR).flatMap(({ fx = [] }) => fx)]);

export const PHNOM_DA = {
  folder: 'phnom-da',
  groundTop: 0,
  crossSection: false,
  // the old canal is a lake, and its water the flood's like all the rest; each scene's water has
  // colours of its own (`fx/water-<scene>`)
  flood: true,
  floodLooks: Object.keys(SCENES),
  layers: [],
  scenes: Object.fromEntries(Object.entries(SCENES).map(withAir)),
  tileKits: PHNOM_DA_KITS,
  backTextures: [],
  dress: {
    ...PHNOM_DA_WATER_DRESS,
    ...PHNOM_DA_CANAL_DRESS,
    ...PHNOM_DA_FIELDS_DRESS,
    ...PHNOM_DA_HILL_DRESS,
    ...PHNOM_DA_CUT_DRESS,
    ...PHNOM_DA_CAVE_DRESS,
    ...PHNOM_DA_COURT_DRESS,
    ...PHNOM_DA_RIDE_DRESS,
    ...PHNOM_DA_TERRACES_DRESS,
    ...PHNOM_DA_VILLAGE_DRESS,
    'bridge-post-near': { sink: 10, lit: [[9, 28]] },
    'bridge-post-far': { sink: 10 },
  },
  decks: {
    ...PHNOM_DA_WATER_DECKS,
    ...PHNOM_DA_FIELDS_DECKS,
    ...PHNOM_DA_HILL_DECKS,
    ...PHNOM_DA_VILLAGE_DECKS,
    ...PHNOM_DA_CANAL_DECKS,
    ...PHNOM_DA_TERRACES_DECKS,
  },
  rides: PHNOM_DA_RIDES,
  fx: [...FX],
  poolRipples: true,
  ambient: [],
};
