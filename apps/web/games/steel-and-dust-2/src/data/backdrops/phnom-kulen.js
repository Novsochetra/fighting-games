import { PHNOM_KULEN_FX, PHNOM_KULEN_SCENES } from './phnom-kulen-scenes.js';
import { PHNOM_KULEN_DRESS, PHNOM_KULEN_KITS } from './phnom-kulen-tiles.js';

// the holy mountain in the morning mist, every zone laid from a tile kit of its own and painted pieces
export const PHNOM_KULEN = {
  folder: 'phnom-kulen',
  groundTop: 0,
  crossSection: false,
  layers: [],
  scenes: PHNOM_KULEN_SCENES,
  tileKits: PHNOM_KULEN_KITS,
  dress: PHNOM_KULEN_DRESS,
  fx: PHNOM_KULEN_FX,
  ambient: [],
};
