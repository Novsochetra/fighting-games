import { GALLERY_ROOF } from './15-ta-prohm-roof.js';
import { GREAT_TREE } from './15-ta-prohm-tree.js';
import { ROOT_TUNNELS } from './15-ta-prohm-tunnels.js';
import { TEMPLE_YARD } from './15-ta-prohm-yard.js';

// the temple the forest took back, late in the afternoon: across its yard among the silk-cotton
// trunks, down through the yard's floor into the galleries under it, up the shaft on the root lift
// onto the roofs among the crowns, and along a fallen trunk into the court of the Great Tree, where
// the Siege Brute comes down out of the sky. The looters stripping the carvings fight in every zone
export const TA_PROHM = {
  name: 'Ta Prohm',
  theme: 'taProhm',
  boss: 'siegeBrute',
  reinforcements: ['knife', 'vineman', 'assassin'],
  crates: ['ration', 'sword', 'ration', 'axe', 'ration', 'spear'],
  props: [],
  // the fallen trunk, the road from the roofs into the court
  pieces: [{ kind: 'tpTrunk', zone: 2, at: 1500 }],
  lakeProps: 'taProhm',
  entry: 'phnomKulenDoorOut',
  endWall: 'tpDoor',
  zones: [TEMPLE_YARD, ROOT_TUNNELS, GALLERY_ROOF, GREAT_TREE],
};
