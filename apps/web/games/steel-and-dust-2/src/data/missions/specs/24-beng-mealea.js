import { NAGA_CAUSEWAY } from './24-beng-mealea-causeway.js';
import { MOAT_CROSSING } from './24-beng-mealea-crossing.js';
import { RUBBLE_FIELD } from './24-beng-mealea-field.js';
import { THE_PASSAGES } from './24-beng-mealea-passages.js';
import { GALLERY_ROOFS } from './24-beng-mealea-roofs.js';
import { FALLEN_SANCTUARY } from './24-beng-mealea-sanctuary.js';

export const BENG_MEALEA = {
  name: 'Beng Mealea',
  theme: 'bengMealea',
  score: 'bengMealea',
  boss: 'ap',
  shotLook: 'pk',
  reinforcements: ['knife', 'vaulter', 'scrapper'],
  // a ration lies in the raiders' camp, in the court under the boards, in the gallery under the roofs
  // and in the raiders' store; the other places take a weapon, and those are off
  crates: ['sword', 'ration', 'ration', 'spear', 'axe', 'ration'],
  props: [],
  lakeProps: 'bengMealea',
  entry: 'samborPreiKukDoorOut',
  entryAtDawn: true,
  entersDry: true,
  throwersClimb: true,
  shakeOverscan: true,
  // pale letters over the morning's pale clouds
  edgedNames: true,
  endWall: 'bengMealeaDoor',
  zones: [
    NAGA_CAUSEWAY,
    MOAT_CROSSING,
    RUBBLE_FIELD,
    GALLERY_ROOFS,
    THE_PASSAGES,
    FALLEN_SANCTUARY,
  ],
};
