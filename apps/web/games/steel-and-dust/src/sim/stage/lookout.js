import { GROUND_Y } from '../../config.js';
import { currentZone } from './mission.js';
import { spawnRaiderAt } from './spawn-enemy.js';

// he leaps in from this far past the screen's left edge, and is this long in the air
const OUTSIDE = 16;
const LEAP_TICKS = 28;
const LEAP_VY = -4.2;

// the first raider a boss calls to a zone with a lookout over its road (`lookout`: his kind, and
// where its boards are) comes in over the heads of the heroes, onto the boards; says whether he did
export function leapOntoLookout(game) {
  const { lookout, left } = currentZone(game);
  if (!lookout || game.stage.lookoutTaken) {
    return false;
  }

  game.stage.lookoutTaken = true;
  const x = left - OUTSIDE;
  const raider = spawnRaiderAt(game, lookout.kind, { x, y: GROUND_Y - lookout.rise });
  Object.assign(raider, {
    entering: true,
    airborne: true,
    state: 'air',
    vx: (lookout.x - x) / LEAP_TICKS,
    vy: LEAP_VY,
  });

  return true;
}
