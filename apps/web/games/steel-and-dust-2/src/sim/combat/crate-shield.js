import { COLORS } from '../../art/colors.js';
import { randomBetween } from '../../lib/math.js';
import { startMove } from '../fighters/actions.js';
import { isPlayer } from '../fighters/loadout.js';
import { shake } from '../fx/camera-fx.js';
import { addFloatText } from '../fx/effects.js';
import { addSparks } from '../fx/particles.js';
import { addBurst } from '../summons/bursts.js';
import { isFacing, isGuarding } from './guard.js';

// ticks two blows must lie apart to count as two, so one swing's many hits crack it once
const APART = 14;

function meetsCrate(game, { attacker, target }) {
  return (
    Boolean(target.def.crate) &&
    game.tickCount - (target.crateStruckAt ?? -APART) >= APART &&
    isGuarding(target) &&
    isFacing(target, attacker)
  );
}

const crateMiddle = (fighter) => ({
  x: fighter.x + fighter.facing * 11 * fighter.scale,
  y: fighter.y - 20 * fighter.scale,
});

function splinters(game, fighter, count) {
  const { x, y } = crateMiddle(fighter);
  for (let i = 0; i < count; i++) {
    game.particles.push({
      kind: 'chunk',
      x,
      y: y + randomBetween(-8, 8),
      vx: fighter.facing * randomBetween(-0.6, 2.2),
      vy: -randomBetween(0.6, 2.8),
      life: randomBetween(16, 28) | 0,
      maxLife: 28,
      color: COLORS.crateWood,
    });
  }

  addSparks(game, { x, y, count, color: COLORS.gold, speed: 2 });
}

function shatter(game, { attacker, target }) {
  const { x, y } = crateMiddle(target);
  splinters(game, target, 12);
  target.def = { ...target.def, ...target.def.bare };
  Object.assign(target, { hitstop: 8, flashTime: 4, vx: -target.facing * 1.4 });
  startMove(game, target, 'crateReel');

  addBurst(game, { sprite: 'bcCrateBurst', x, y: target.y, direction: target.facing });
  addFloatText(game, { x, y: y - 24, text: 'crate broken!', color: COLORS.orange });
  shake(game, 3, 10);
  game.io.sfx('break', false, { x });

  attacker.hitstop = Math.max(attacker.hitstop || 0, 6);
  if (isPlayer(attacker)) {
    attacker.hitConfirmed = true;
  }
}

// a blow from the front lands on the crate he holds up. True when it is the one that breaks it,
// and is spent on it; an earlier one only cracks it and goes on as any blow on a shield does
export function strikeCrate(game, hit) {
  const { target } = hit;
  if (!meetsCrate(game, hit)) {
    return false;
  }

  target.crateStruckAt = game.tickCount;
  target.crateBlows = (target.crateBlows ?? 0) + 1;
  const worn = target.def.crate[target.crateBlows - 1];
  if (!worn) {
    shatter(game, hit);
    return true;
  }

  target.def = { ...target.def, sprite: worn };
  splinters(game, target, 4);

  return false;
}
