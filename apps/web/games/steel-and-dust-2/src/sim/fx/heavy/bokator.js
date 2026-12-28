import { BOKATOR_HEAVY_ART as ART } from '../../../art/heavy-fx/bokator.js';
import { coilFlame, FLAME_HOLD, flameTick, spendFlame } from './bokator-bursts.js';
import { BOKATOR_PARTICLE_MOVERS, breathIn, kickDust } from './bokator-particles.js';
import { chestOf, fxSparks } from './default-kit.js';

// he plants before he strikes: bronze dust puffs off his feet as they grip the ground
function windup(game, fighter) {
  if (fighter.airborne) {
    return;
  }

  const feet = { x: fighter.x, y: fighter.y };
  kickDust(game, { ...feet, direction: -fighter.facing, count: 2, speed: 1.2 });
  kickDust(game, { ...feet, direction: fighter.facing, count: 1, speed: 0.8 });
}

// golden breath drawn in, coiling round his chest; a charged blow has the gold flame rising behind him
// too, but only on the ground, as one left hanging in the air would not follow him
function gather(game, fighter, move, time) {
  if (time % 2 === 0) {
    breathIn(game, chestOf(fighter), { count: 2, spin: 0.13 * fighter.facing });
  }

  if (move.chargeLevel && time === flameTick(move) && !fighter.airborne) {
    coilFlame(game, fighter, move);
  }
}

function release(game, fighter) {
  if (fighter.airborne) {
    return;
  }

  const back = { x: fighter.x - fighter.facing * 4, y: fighter.y };
  kickDust(game, { ...back, direction: -fighter.facing, count: 4, speed: 2.4 });
}

// a strike that lands nothing spends the flame behind him all the same
function trail(game, fighter, move, time) {
  if (time === move.startup + FLAME_HOLD) {
    spendFlame(game, fighter);
  }
}

// one thing at a time: the painted burst of his fight trail is the blow, and here only a few sparks
// fly off it, fewer from a move that lands many times
function impact(game, hit) {
  spendFlame(game, hit.attacker);
  const count = hit.move.multiHit ? 2 : 6;
  fxSparks(game, { x: hit.x, y: hit.y, count, color: ART.hot, speed: 3.4 });
}

export const BOKATOR_HEAVY_KIT = {
  sounds: { charge: 'heavyBokatorCharge', release: 'heavyBokatorRelease' },
  windup,
  gather,
  release,
  trail,
  impact,
  particles: BOKATOR_PARTICLE_MOVERS,
};
