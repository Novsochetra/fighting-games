import { CAUSEWAY } from './28-banteay-srei-dawn-causeway.js';
import { OLD_COURTS } from './28-banteay-srei-dawn-courts.js';
import { OLD_HALL } from './28-banteay-srei-dawn-hall.js';
import { OLD_MOAT } from './28-banteay-srei-dawn-moat.js';
import { OLD_PLATFORM } from './28-banteay-srei-dawn-platform.js';
import { SUGAR_PALM_ROAD } from './28-banteay-srei-dawn-road.js';

export const BANTEAY_SREI_DAWN = {
  name: 'Banteay Srei',
  theme: 'banteaySreiDawn',
  boss: 'tyrant',
  shakeOverscan: 'edges',
  reinforcements: ['grunt', 'knife', 'sling'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  props: [],
  outlinedWords: true,
  entry: 'banteaySreiVillageDoorOut',
  endWall: 'banteaySreiDawnDoor',
  noEntryOverWalls: true,
  raidersKeepDry: true,
  zones: [SUGAR_PALM_ROAD, CAUSEWAY, OLD_MOAT, OLD_COURTS, OLD_HALL, OLD_PLATFORM],
};
