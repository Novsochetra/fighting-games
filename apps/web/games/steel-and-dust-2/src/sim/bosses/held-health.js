import { BOSS_KITS } from '../../data/enemies/boss-kits/index.js';
import { heldHealth } from './beats.js';

// what a blow takes of a fighter's health: a boss who plays in beats keeps what the last of them
// needs, and its plates show it (false-naga-plates.js)
export function takenOf(target, damage) {
  const kit = target.def?.boss ? BOSS_KITS[target.kind] : null;
  if (!kit?.beats) {
    return damage;
  }

  return Math.min(damage, Math.max(0, target.hp - heldHealth(target, kit)));
}
