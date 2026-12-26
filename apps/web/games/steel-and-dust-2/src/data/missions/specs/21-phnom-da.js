import { OLD_CANAL } from './21-phnom-da-canal.js';
import { TOWERS_COURT } from './21-phnom-da-court.js';
import { LATERITE_CUT } from './21-phnom-da-cut.js';
import { THE_CAVE } from './21-phnom-da-cave.js';
import { DROWNED_FIELDS } from './21-phnom-da-fields.js';
import { BRICK_TERRACES } from './21-phnom-da-terraces.js';
import { STILT_VILLAGE } from './21-phnom-da-village.js';

export const PHNOM_DA = {
  name: 'Phnom Da',
  theme: 'phnomDa',
  score: 'phnomDa',
  boss: 'yeak',
  shotLook: 'pk',
  reinforcements: ['diver', 'poler', 'knife'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  props: [],
  lakeProps: 'phnomDa',
  entry: 'banteaySreiDoorOut',
  entryInMist: true,
  endWall: 'phnomDaDoor',
  // the water shakes to the screen's very edge: no strip of the still sky beside it
  shakeOverscan: true,
  zones: [
    DROWNED_FIELDS,
    OLD_CANAL,
    STILT_VILLAGE,
    LATERITE_CUT,
    THE_CAVE,
    BRICK_TERRACES,
    TOWERS_COURT,
  ],
};
