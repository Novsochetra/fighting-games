import { SANGKER_BRIDGE } from './26-phnom-banan-bridge.js';
import { THE_DEEP } from './26-phnom-banan-deep.js';
import { RIVERBANK } from './26-phnom-banan-river.js';
import { SHRINE_CAVE } from './26-phnom-banan-shrine.js';
import { NAGA_STAIR } from './26-phnom-banan-stair.js';
import { FIVE_TOWERS } from './26-phnom-banan-towers.js';

export const PHNOM_BANAN = {
  name: 'Phnom Banan',
  theme: 'phnomBanan',
  boss: 'warden',
  reinforcements: ['knife', 'jackal', 'grunt'],
  // rations at the bridge, the plaza and the first landing: the spots between them lie in the creek's,
  // the basins' and the cave river's way, and the river terrace's stands on the water wheel's trough
  crates: ['sword', 'axe', 'ration', 'spear', 'ration', 'ration', 'axe', 'sword', 'spear'],
  props: [],
  lakeProps: 'phnomBanan',
  entry: 'banteayChhmarDoorOut',
  endWall: 'phnomBananDoor',
  noEntryOverWalls: true,
  wordRim: 'wordRim',
  zones: [RIVERBANK, SANGKER_BRIDGE, NAGA_STAIR, SHRINE_CAVE, THE_DEEP, FIVE_TOWERS],
};
