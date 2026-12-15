import { BURNING_GALLERIES } from './20-banteay-srei-burn.js';
import { SANCTUARY_COURT } from './20-banteay-srei-court.js';
import { MOAT_CAUSEWAY } from './20-banteay-srei-moat.js';
import { LIBRARY_TERRACES } from './20-banteay-srei-terrace.js';
import { GATE_WALL } from './20-banteay-srei-wall.js';

export const BANTEAY_SREI = {
  name: 'Banteay Srei',
  theme: 'banteaySrei',
  boss: 'pheh',
  reinforcements: ['lurker', 'firepot', 'mantlet'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  props: [],
  lakeProps: 'kohKer',
  entry: 'kohRongDoorOut',
  entryAtDawn: true,
  endWall: 'banteaySreiDoor',
  zones: [MOAT_CAUSEWAY, GATE_WALL, BURNING_GALLERIES, LIBRARY_TERRACES, SANCTUARY_COURT],
};
