import { COLORS } from '../../art/colors.js';
import { sweepOff } from '../bosses/ap-flight.js';
import { isStone } from '../bosses/stone.js';
import { floorUnder } from '../fighters/terrain-motion.js';
import { releaseToken } from '../fighters/tokens.js';
import { shake } from '../fx/camera-fx.js';
import { letGo } from '../fx/kept-gear.js';
import { addSparks } from '../fx/particles.js';

const RISE_GRACE = 150;

const isMovable = (enemy) =>
  enemy.side === 'enemy' &&
  enemy.state !== 'ko' &&
  !isStone(enemy) &&
  !enemy.def?.wades &&
  !enemy.def?.hangs;

function throwBack(game, enemy, side) {
  releaseToken(game, enemy);
  if (enemy.def?.floats) {
    sweepOff(game, enemy, side);
    return;
  }

  Object.assign(enemy, { move: null, state: 'juggle', airborne: true, vy: -3 });
  enemy.vx = side * 3;
  letGo(game, { bearer: enemy, direction: side });
}

function knockBackNearby(game, hero) {
  for (const enemy of game.fighters) {
    if (!isMovable(enemy) || Math.abs(enemy.x - hero.x) >= 90) {
      continue;
    }

    throwBack(game, enemy, enemy.x < hero.x ? -1 : 1);
  }
}

// a fallen hero gets up whole where they fell, throwing back every raider close by
export function reviveHero(game, hero) {
  Object.assign(hero, { hp: hero.maxHp, hpLag: hero.maxHp, state: 'getup', stateTime: 0 });
  const y = floorUnder(game.terrain, hero);
  Object.assign(hero, { airborne: false, y, vy: 0, invincible: RISE_GRACE });
  game.io.sfx('go');
  shake(game, 3, 10);
  knockBackNearby(game, hero);
  addSparks(game, { x: hero.x, y: hero.y - 20, count: 20, color: COLORS.butter, speed: 3.5 });
}
