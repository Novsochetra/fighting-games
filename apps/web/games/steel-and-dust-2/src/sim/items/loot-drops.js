import { CHEST_DROP, RAIDER_DROP } from '../../data/loot.js';
import { isMissionBoss } from '../stage/mission.js';
import { dropChest } from './loot-chest.js';
import { repeatKind, spillPieces } from './loot-pieces.js';
import { lootChance, lootCount } from './loot-random.js';

function purseDrop(game) {
  const kinds = repeatKind('coin', lootCount(game, RAIDER_DROP.coins));
  if (lootChance(game, RAIDER_DROP.gemChance)) {
    kinds.push('gem');
  }

  return kinds;
}

// not every raider pays: most fall with empty pockets
function raiderKinds(game) {
  const kinds = lootChance(game, RAIDER_DROP.chance) ? purseDrop(game) : [];
  if (lootChance(game, RAIDER_DROP.appleChance)) {
    kinds.push('apple');
  }

  return kinds;
}

export function chestContents({ coins, gems, apples }) {
  return [...repeatKind('coin', coins), ...repeatKind('gem', gems), ...repeatKind('apple', apples)];
}

export function lootOf(game, enemy) {
  if (!enemy.def.boss) {
    return raiderKinds(game);
  }

  return chestContents(isMissionBoss(game, enemy) ? CHEST_DROP.missionBoss : CHEST_DROP.midBoss);
}

// a raider spills its coins where it falls; a boss leaves a chest that bursts open, but the
// water the False Naga held back brings its own up (bosses/false-naga-chest.js)
export function dropLoot(game, enemy) {
  // one who ran from her light has let go of it all already (brains/enemy/spooked.js)
  if (enemy.emptied) {
    return;
  }

  if (enemy.def.inPools) {
    return;
  }

  const { x, y } = enemy;
  const kinds = lootOf(game, enemy);
  if (enemy.def.boss) {
    dropChest(game, { x, y, contents: kinds });
    return;
  }

  spillPieces(game, { kinds, x, y: y - 16 * enemy.scale, spread: 1.5 });
}
