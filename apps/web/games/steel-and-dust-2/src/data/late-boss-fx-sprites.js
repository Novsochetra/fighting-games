import { FALSE_NAGA_FX_SPRITES } from './false-naga-fx-sprites.js';
import { BANTEAY_CHHMAR_FX_SPRITES } from './fx-sprites-banteay-chhmar.js';
import { KRUT_FX_SPRITES } from './fx-sprites-krut.js';
import { GRAVITY_WARDEN_FX_SPRITES } from './gravity-warden-fx-sprites.js';
import { SIEGE_BRUTE_FX_SPRITES } from './siege-brute-fx-sprites.js';
import { PRISM_HUNTER_FX_SPRITES } from './prism-hunter-fx-sprites.js';
import { SIGNAL_TYRANT_FX_SPRITES } from './signal-tyrant-fx-sprites.js';
import { PRESSURE_KING_FX_SPRITES } from './pressure-king-fx-sprites.js';

// the effects of the bosses who came last, each with a file of his own
export const LATE_BOSS_FX_SPRITES = {
  ...FALSE_NAGA_FX_SPRITES,
  ...KRUT_FX_SPRITES,
  ...BANTEAY_CHHMAR_FX_SPRITES,
  ...GRAVITY_WARDEN_FX_SPRITES,
  ...SIGNAL_TYRANT_FX_SPRITES,
  ...PRESSURE_KING_FX_SPRITES,
  ...SIEGE_BRUTE_FX_SPRITES,
  ...PRISM_HUNTER_FX_SPRITES,
};
