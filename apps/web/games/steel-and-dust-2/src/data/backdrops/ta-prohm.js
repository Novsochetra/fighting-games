import { TA_PROHM_DRESS } from './ta-prohm-dress.js';
import { TA_PROHM_RIDES } from './ta-prohm-rides.js';
import { TA_PROHM_SCENES } from './ta-prohm-scenes.js';

// the temple the forest took back, late in the afternoon: a yard of heaved paving among the
// silk-cotton trunks, the galleries under it, their roofs among the crowns and the court of the
// Great Tree. Every zone has its own far plate and its ground laid from its own tile kit
export const TA_PROHM = {
  folder: 'ta-prohm',
  crossSection: false,
  layers: [],
  scenes: TA_PROHM_SCENES,
  tileKits: [
    {
      name: 'tpYard',
      blocks: true,
      caps: true,
      shade: 'laterite',
      depthShade: 0.12,
      depthMax: 0.48,
    },
    {
      name: 'tpTunnel',
      blocks: true,
      caps: true,
      // the stones that come loose from the squeeze's ceiling are its own bricks
      bricks: { width: 24, course: 16, shifts: [0, 8, 16, 8] },
      shade: 'gallery',
      backShade: 0.1,
      depthShade: 0.1,
      depthMax: 0.4,
    },
    {
      name: 'tpRoof',
      blocks: true,
      caps: true,
      // a bank over a gap ends in whole stones, not in slivers of them
      wholeEnds: { width: 32, course: 16, shifts: [0, 16, 8, 24] },
      shade: 'roof',
      depthShade: 0.12,
      depthMax: 0.42,
    },
    {
      name: 'tpTree',
      blocks: true,
      caps: true,
      shade: 'court',
      depthShade: 0.12,
      depthMax: 0.42,
    },
  ],
  backTextures: ['back-hall', 'back-niches', 'back-roots', 'back-earth'],
  // the Roof's root bridge and hanging stones and the court's root arch: decks drawn from a picture
  decks: {
    rootBridge: { file: 'root-bridge', walk: 7 },
    hangingStone: { file: 'hanging-stone', walk: 164, sink: 2 },
    rootArch: { file: 'dress/root-arch', walk: 3 },
  },
  dress: TA_PROHM_DRESS,
  fallingBlocks: {
    hanger: 'fx-root-fist',
    open: 'fx-root-fist-open',
    block: 'fx-block-level',
    shatter: 'fx-block-small',
    prop: 'prop-loaded',
    propFallen: 'prop-fallen',
    propStone: 'prop-stone',
  },
  rides: TA_PROHM_RIDES,
  ambient: [],
};
