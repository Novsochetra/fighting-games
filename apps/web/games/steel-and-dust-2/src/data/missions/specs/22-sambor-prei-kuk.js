import { THE_DIG } from './22-sambor-prei-kuk-dig.js';
import { FIG_RUIN } from './22-sambor-prei-kuk-fig.js';
import { DRY_FOREST } from './22-sambor-prei-kuk-forest.js';
import { THE_GALLERY } from './22-sambor-prei-kuk-gallery.js';
import { MOAT_CAUSEWAY } from './22-sambor-prei-kuk-moat.js';
import { OLD_MOAT } from './22-sambor-prei-kuk-raft.js';
import { THE_RAVINE } from './22-sambor-prei-kuk-ravine.js';
import { LION_TERRACE } from './22-sambor-prei-kuk-terrace.js';

export const SAMBOR_PREI_KUK = {
  name: 'Sambor Prei Kuk',
  theme: 'samborPreiKuk',
  score: 'samborPreiKuk',
  boss: 'singha',
  shotLook: 'pk',
  reinforcements: ['knife', 'assassin', 'hodman'],
  crates: ['ration', 'sword', 'ration', 'spear', 'ration', 'axe'],
  props: [],
  lakeProps: 'sambor',
  shakeOverscan: 'edges',
  entry: 'phnomDaDoorOut',
  endWall: 'samborPreiKukDoor',
  zones: [
    DRY_FOREST,
    OLD_MOAT,
    MOAT_CAUSEWAY,
    THE_RAVINE,
    FIG_RUIN,
    THE_DIG,
    THE_GALLERY,
    LION_TERRACE,
  ],
};
