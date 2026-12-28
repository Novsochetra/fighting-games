import { ultDamageToBoss } from '../../data/boss-toughness.js';
import { difficultyOf } from '../../data/difficulty.js';
import { isStone } from '../bosses/stone.js';
import { isPlayer } from '../fighters/loadout.js';
import { isExposed } from './exposed.js';

// one whose plates are shut (`shedsBlows`) is hurt by only this share of a blow until it rests
export const isShed = (target) => Boolean(target.def?.shedsBlows) && !isExposed(target);

// an ultimate clears the whole screen, so its blow finds both bodies of a pair, whose health is one;
// the blows it deals to one raider at a time (`inTurn`) are only shared out between them
const bodiesStruck = ({ twin }, { inTurn }) => (twin && !inTurn && !isStone(twin) ? 2 : 1);

// a body of stone takes only a share of a blow (`hard`), but all of it and more while it lies open
const shareTaken = (target) => (isExposed(target) ? 2 : (target.def?.hard ?? 1));

function enemyDamage(target, move) {
  const damage = isShed(target)
    ? Math.max(1, Math.round(move.damage * target.def.shedsBlows))
    : move.damage * shareTaken(target);

  if (!move.ultimate || !target.def.boss) {
    return damage;
  }

  return ultDamageToBoss(damage) / bodiesStruck(target, move);
}

export function damageOf(game, target, move) {
  return isPlayer(target)
    ? Math.max(1, Math.round(move.damage * difficultyOf(game.settings).damage))
    : enemyDamage(target, move);
}
