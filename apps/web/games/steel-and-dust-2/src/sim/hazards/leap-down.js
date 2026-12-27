import { mayStrike } from '../brains/enemy/turns.js';
import { startMove } from '../fighters/actions.js';
import { shake } from '../fx/camera-fx.js';
import { puffWhereHeLands } from '../fx/soil.js';

// a raider knocked about in the air never lands his stab
const FALLING = new Set(['air', 'idle', 'walk']);

// a raider leaping out of hiding strikes the spot he lands on, or only lands there where as many strike
// as may at once; true once his leap is over, whether he landed it or was knocked out of the air
export function strikeAsHeLands(game, raider) {
  const falls = !raider.removed && FALLING.has(raider.state);
  if (falls && raider.airborne) {
    return false;
  }

  raider.dropping = false;
  if (falls) {
    if (mayStrike(game, raider)) {
      startMove(game, raider, 'dropSlam');
    }

    puffWhereHeLands(game, raider);
    shake(game, 1, 6);
  }

  return true;
}
