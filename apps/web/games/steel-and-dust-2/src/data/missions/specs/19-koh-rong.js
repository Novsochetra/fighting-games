import { THE_COVE } from './19-koh-rong-cove.js';
import { LIGHTHOUSE_HILL } from './19-koh-rong-hill.js';
import { LONG_PIER } from './19-koh-rong-pier.js';
import { STILT_VILLAGE } from './19-koh-rong-village.js';
import { SUNSET_BEACH } from './19-koh-rong-beach.js';

export const KOH_RONG = {
  name: 'Koh Rong',
  theme: 'kohRong',
  boss: 'yutthka',
  reinforcements: ['knife', 'assassin', 'scorpion'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  props: [],
  lakeProps: 'kohRong',
  entry: 'bokorDoorOut',
  entryAtDusk: true,
  endWall: 'kohRongDoor',
  zones: [SUNSET_BEACH, STILT_VILLAGE, LONG_PIER, LIGHTHOUSE_HILL, THE_COVE],
};
