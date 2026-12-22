import { CANAL_AIR } from './phnom-da-air-canal.js';
import { CAVE_AIR } from './phnom-da-air-cave.js';
import { COURT_AIR } from './phnom-da-air-court.js';
import { CUT_AIR } from './phnom-da-air-cut.js';
import { FIELDS_AIR } from './phnom-da-air-fields.js';
import { TERRACES_AIR } from './phnom-da-air-terraces.js';
import { VILLAGE_AIR } from './phnom-da-air-village.js';

// what moves in each scene's air; a scene names in `fx` the pictures it plays from beyond the
// road's own set (an animal of the dressing that swims: 'dress/duck-0')
export const PHNOM_DA_AIR = {
  fields: FIELDS_AIR,
  canal: CANAL_AIR,
  village: VILLAGE_AIR,
  cut: CUT_AIR,
  cave: CAVE_AIR,
  terraces: TERRACES_AIR,
  court: COURT_AIR,
};
