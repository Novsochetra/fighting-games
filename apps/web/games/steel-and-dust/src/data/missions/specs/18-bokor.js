import { CELLARS } from './18-bokor-cellars.js';
import { CHAPEL_HEATH } from './18-bokor-heath.js';
import { CLIFF_ROAD } from './18-bokor-road.js';
import { ROOF_TERRACE } from './18-bokor-roof.js';
import { HOTEL_TERRACES } from './18-bokor-terraces.js';

export const BOKOR = {
  name: 'Bokor Mountain',
  theme: 'bokor',
  boss: 'lamplighter',
  reinforcements: ['knife', 'assassin', 'bomber'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  props: [],
  lakeProps: 'bokor',
  entry: 'kohKerDoorOut',
  entryInMist: true,
  endWall: 'bokorDoor',
  zones: [CLIFF_ROAD, CHAPEL_HEATH, HOTEL_TERRACES, CELLARS, ROOF_TERRACE],
};
