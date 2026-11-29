import { VIEW_WIDTH } from '../../config.js';
import { clamp } from '../../lib/math.js';
import { missionOf } from './mission.js';

// two heroes on the road share the screen: the camera keeps their middle in the centre, and the
// screen's edges hold each one in, so neither can walk off and leave the other behind
function heroesMiddle(game) {
  const { player, partner } = game;
  if (!partner || partner.away) {
    return player.x - VIEW_WIDTH * 0.42;
  }

  return (player.x + partner.x) / 2 - VIEW_WIDTH / 2;
}

// the camera keeps the hero a little left of center, inside the zone when one is running
export function cameraTarget(game) {
  const { left, right } = game.arena ?? { left: 0, right: missionOf(game).length };

  return clamp(heroesMiddle(game), left, right - VIEW_WIDTH);
}

export function updateCamera(game) {
  const camera = game.camera;
  const target = cameraTarget(game);
  camera.x += (target - camera.x) * 0.12;
  if (Math.abs(target - camera.x) < 0.3) {
    camera.x = target;
  }
}
