import { DRY_BARAY } from './27-banteay-chhmar-baray.js';
import { LONG_CAUSEWAY } from './27-banteay-chhmar-causeway.js';
import { CARVED_GALLERY } from './27-banteay-chhmar-gallery.js';
import { FALLEN_HEART } from './27-banteay-chhmar-heart.js';
import { THE_MOAT } from './27-banteay-chhmar-moat.js';
import { SUN_SANCTUARY } from './27-banteay-chhmar-sanctuary.js';
import { NUMBERING_YARD } from './27-banteay-chhmar-yard.js';

export const BANTEAY_CHHMAR = {
  name: 'Banteay Chhmar',
  theme: 'banteayChhmar',
  boss: 'hiveTitan',
  score: 'banteayChhmar',
  reinforcements: ['sawyer', 'knife', 'crater'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  props: [],
  lakeProps: 'banteayChhmar',
  outlinedWords: true,
  entry: 'preahKhanDoorOut',
  endWall: 'banteayChhmarDoor',
  noEntryOverWalls: true,
  zones: [
    DRY_BARAY,
    LONG_CAUSEWAY,
    THE_MOAT,
    CARVED_GALLERY,
    NUMBERING_YARD,
    FALLEN_HEART,
    SUN_SANCTUARY,
  ],
};
