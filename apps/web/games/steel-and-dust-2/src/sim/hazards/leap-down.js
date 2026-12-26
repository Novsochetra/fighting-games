import { PAINTED_THEMES } from '../../art/painted-themes/index.js';
import { mayStrike } from '../brains/enemy/turns.js';
import { startMove } from '../fighters/actions.js';
import { shake } from '../fx/camera-fx.js';
import { puffSoil } from '../fx/canopy-fx.js';
import { missionOf } from '../stage/mission.js';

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

    puffSoil(game, {
      x: raider.x,
      y: raider.y,
      soil: PAINTED_THEMES[missionOf(game).theme].ground.sand,
    });
    shake(game, 1, 6);
  }

  return true;
}
