import { COLORS } from '../../art/colors.js';
import { FX_COLORS } from '../../art/fx-colors.js';

const flashes = new WeakMap();

// one who is struck again before he has gone dark would be one flat white shape for as long as the blows
// fell: he flashes for `lasts` ticks and takes no other flash till `again` (`flash` on his type)
function isLit(fighter, { lasts, again }, tickCount) {
  const since = tickCount - (flashes.get(fighter) ?? -Infinity);
  if (since >= again || since < 0) {
    flashes.set(fighter, tickCount);

    return true;
  }

  return since < lasts;
}

function flashColor(fighter) {
  if (fighter.flashTime > 0) {
    return COLORS.white;
  }

  return fighter.armorFlash > 0 && !fighter.frozen ? COLORS.gold : null;
}

export function hitTint(fighter, tickCount) {
  const color = flashColor(fighter);
  const { flash } = fighter.def;
  if (color && (!flash || isLit(fighter, flash, tickCount))) {
    return color;
  }

  return fighter.frozen ? FX_COLORS.iceBody : null;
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
