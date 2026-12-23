import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';

export function hitTint(fighter) {
  if (fighter.flashTime > 0) {
    return COLORS.white;
  }

  if (fighter.frozen) {
    return FX_COLORS.iceBody;
  }

  return fighter.armorFlash > 0 ? COLORS.gold : null;
}

// a blow turns a whole raider white or gold; over a giant the white is only a flash of light, or it
// would blot him out for most of the fight, and the gold is an edge round him (enemy-fighter.js). One who
// is all face and hair (`goldWash`) shows both through the gold
const GIANT_FLASH = 0.38;

export function washOf({ wades, goldWash }, tint) {
  if (wades) {
    return tint === COLORS.gold ? 0 : GIANT_FLASH;
  }

  return tint === COLORS.gold ? (goldWash ?? 1) : 1;
}
