import { NEAK_PEAN_EGRETS } from './neak-pean-dress-egret.js';
import { playing, still } from './neak-pean-dress-make.js';

// the Edge's own set pieces, and the shadows its `lights` lay
const OWN = `ed-jetty ed-pavilion ed-bund ed-winch ed-lamp-post ed-crate
  ed-cast-small ed-cast-deck ed-cast-tree ed-cast-palm ed-buffalo
  ed-boards`;

// the dyke's whole face, laid over the tiles in the road's own columns
const DYKE = 'ed-dyke-a ed-dyke-b ed-dyke-c ed-dyke-d';

export const NEAK_PEAN_EDGE_DRESS = {
  ...NEAK_PEAN_EGRETS,
  ...playing('ed-spirit-house', 4, 7),
  ...still(OWN),
  ...still(DYKE, { anchor: 'left' }),
  // the lamp stands over the bricks it lights, which play
  ...playing('ed-glow-lamp', 4, 11, { live: true }),
  'ed-lamp-hung': { live: true },
  ...playing('ed-hearth ed-hearth-glow', 6, 6),
  ...playing('ed-great-tree', 4, 22),
  ...playing('ed-weir', 8, 4),
  ...playing('ed-pools', 8, 4),
  ...still('ox-cart-jars'),
  ...still('ed-hide-jars ed-hide-canoe', { sink: 1 }),
  // the rope before its crates lies two rows lower than they stand
  ...still('ed-hide-stores', { sink: 3 }),
};
