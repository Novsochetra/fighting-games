import { BURNING_PIECES, LIVING_PIECES } from './sambor-prei-kuk-dress-life.js';
import { FOREST_PIECES } from './sambor-prei-kuk-dress-forest.js';
import { ON_SHADOW } from './sambor-prei-kuk-dress-kit.js';
import { MOAT_PIECES } from './sambor-prei-kuk-dress-moat.js';
import { RAVINE_PIECES } from './sambor-prei-kuk-dress-ravine.js';
import { TERRACE_PIECES } from './sambor-prei-kuk-dress-terrace.js';
import {
  COVER_PIECES,
  FLAT_PIECES,
  GREAT_PIECES,
  GRIPPING,
  HANGING_PIECES,
  HANGING_ROOTS,
  PASSING_PIECES,
  PROP_PIECES,
  SMALL_PIECES,
} from './sambor-prei-kuk-dress-pieces.js';

const still = (names, place = {}) => Object.fromEntries(names.map((name) => [name, place]));

const RIM_ROOTS = Object.fromEntries(
  Object.entries(GRIPPING).map(([name, below]) => [name, { sink: below }]),
);

export const SAMBOR_PREI_KUK_DRESS = {
  ...still([...COVER_PIECES, ...SMALL_PIECES, ...GREAT_PIECES], ON_SHADOW),
  ...still(FLAT_PIECES),
  ...still([...PASSING_PIECES, ...PROP_PIECES]),
  ...still(HANGING_PIECES, { lift: 2 }),
  // their knuckles grip the stone's lower edge
  ...still(HANGING_ROOTS, { lift: 5 }),
  ...RIM_ROOTS,
  ...BURNING_PIECES,
  ...LIVING_PIECES,
  ...FOREST_PIECES,
  ...MOAT_PIECES,
  ...TERRACE_PIECES,
  ...RAVINE_PIECES,
};
