import { SAMBOR_PREI_KUK_DECKS } from './sambor-prei-kuk-decks.js';
import { DIG_SCENE } from './sambor-prei-kuk-dig.js';
import { SAMBOR_PREI_KUK_DRESS } from './sambor-prei-kuk-dress.js';
import { FIG_SCENE } from './sambor-prei-kuk-fig.js';
import { FOREST_SCENE } from './sambor-prei-kuk-forest.js';
import { SAMBOR_PREI_KUK_FX } from './sambor-prei-kuk-fx.js';
import { GALLERY_SCENE } from './sambor-prei-kuk-gallery.js';
import { SAMBOR_PREI_KUK_KITS } from './sambor-prei-kuk-kits.js';
import { MOAT_SCENE } from './sambor-prei-kuk-moat.js';
import { RAFT_SCENE } from './sambor-prei-kuk-raft.js';
import { RAVINE_SCENE } from './sambor-prei-kuk-ravine.js';
import { SAMBOR_PREI_KUK_RIDES } from './sambor-prei-kuk-rides.js';
import { TERRACE_SCENE } from './sambor-prei-kuk-terrace.js';
import { SAMBOR_PREI_KUK_TOPPLES } from './sambor-prei-kuk-topples.js';

// one morning from the forest floor to the top of the old brick city, laid wholly from tile kits
export const SAMBOR_PREI_KUK = {
  folder: 'sambor-prei-kuk',
  groundTop: 0,
  crossSection: false,
  layers: [],
  scenes: {
    forest: FOREST_SCENE,
    raft: RAFT_SCENE,
    moat: MOAT_SCENE,
    ravine: RAVINE_SCENE,
    fig: FIG_SCENE,
    dig: DIG_SCENE,
    gallery: GALLERY_SCENE,
    terrace: TERRACE_SCENE,
  },
  tileKits: SAMBOR_PREI_KUK_KITS,
  backTextures: ['sp-shaft-dig-low', 'gallery-wall'],
  dress: SAMBOR_PREI_KUK_DRESS,
  decks: SAMBOR_PREI_KUK_DECKS,
  rides: SAMBOR_PREI_KUK_RIDES,
  fx: SAMBOR_PREI_KUK_FX,
  topples: SAMBOR_PREI_KUK_TOPPLES,
  // the Dig's props and the blocks they hold up, and a lump of its loose footing
  fallingBlocks: {
    prop: 'dig-prop-log',
    propFallen: 'dig-prop-log-fallen',
    propStone: 'dig-prop-block',
    shatter: 'dig-lump',
    seam: 'dig-lump-seam',
    scar: 'dig-lump-scar',
  },
  lake: { laps: true },
  // what can be broken stands out of a cave's shade, as the fighters do, and is never taken for its wall
  propsInLight: true,
  ambient: [],
};
