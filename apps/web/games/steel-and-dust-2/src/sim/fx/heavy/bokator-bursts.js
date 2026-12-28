import { fxLength } from '../../../data/fx-sprites.js';
import { addBurst } from '../../summons/bursts.js';
import { shedLeaf } from './bokator-particles.js';

// the gold flame his ultimate opens with burns fullest halfway through its strip, so it is lit that
// far ahead of the strike; only a charged blow coils in it, the longer the charge the taller
const FLAME_PEAK = fxLength('gather') / 2;
const FLAME_SIZES = { C1: 1, C2: 1.1 };
const FLAME_BACK = 5;

// the flame is spent into the blow as it lands, or a few ticks after a strike that lands nothing,
// breaking into gold leaf; left to burn out it would stand there as he drives on without it
export const FLAME_HOLD = 3;
const FLAME_HEART = 18;

export function flameTick(move) {
  return Math.max(0, move.startup - FLAME_PEAK);
}

export function coilFlame(game, fighter, move) {
  addBurst(game, {
    sprite: 'gather',
    x: fighter.x - fighter.facing * FLAME_BACK,
    y: fighter.y,
    scale: FLAME_SIZES[move.id],
    direction: fighter.facing,
    behind: true,
  });
}

const burning = (summon) =>
  summon.kind === 'burst' && summon.sprite === 'gather' && summon.time < fxLength('gather');

export function spendFlame(game, fighter) {
  for (const flame of game.summons.filter(burning)) {
    flame.time = fxLength('gather');
    const heart = { x: flame.x, y: flame.y - FLAME_HEART * flame.scale };
    shedLeaf(game, heart, { count: 3, lift: 0.9, direction: fighter.facing });
  }
}
