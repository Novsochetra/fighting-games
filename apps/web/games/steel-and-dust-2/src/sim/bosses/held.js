import { BOSS_KITS } from '../../data/enemies/boss-kits/index.js';
import { hasShown } from '../brains/enemy/kit-turns.js';
import { isMissionBoss } from '../stage/mission.js';
import { heldHealth } from './beats.js';

const kitOf = ({ def, kind }) => (def?.boss && BOSS_KITS[kind]) || {};

// a boss who plays in beats keeps what the last of them needs, and its plates show it
// (false-naga-plates.js). Another may be held at a share of his health (`holds` in his kit) until a move of
// his has come once, however hard he is struck; on his own road alone, as his ultimate comes on no other
function leastHp(game, fighter) {
  const kit = kitOf(fighter);
  if (kit.beats) {
    return heldHealth(fighter, kit);
  }

  if (!kit.holds || !isMissionBoss(game, fighter)) {
    return 0;
  }

  const hold = kit.holds.find(({ until }) => !hasShown(fighter, until));

  return hold ? fighter.maxHp * hold.at : 0;
}

export function hpAfter(game, fighter, damage, spares = false) {
  const least = Math.min(fighter.hp, Math.max(leastHp(game, fighter), spares ? 1 : 0));

  return Math.max(least, fighter.hp - damage);
}

export function isHeld(game, fighter) {
  const least = leastHp(game, fighter);

  return least > 0 && fighter.hp <= least;
}

// the number a blow is written with: of one who plays in beats, what it took
export function countedOf(game, fighter, damage) {
  if (!kitOf(fighter).beats) {
    return damage;
  }

  return Math.min(damage, Math.max(0, fighter.hp - leastHp(game, fighter)));
}
