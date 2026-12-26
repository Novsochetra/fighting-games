import { missionOf } from '../../stage/mission.js';
import { faceAhead, groundAt } from '../../stage/terrain.js';
import { HOP_REACH, isResting } from './hop.js';
import { standStill } from './movement.js';

const AT_IT = 3;

// one who is about to hop over it has to be walking (climb.js)
function hopsOver({ terrain }, raider, faceX) {
  const rise = raider.y - groundAt(terrain, faceX + raider.facing / 2);

  return raider.walkDirection > 0 && rise <= HOP_REACH && !isResting(raider);
}

// a road's own crew (`crew`) stands still at a wall in their way, ahead or at their back, where others
// walk on the spot
export function stopAtFace(game, raider) {
  if (raider.state !== 'walk' || raider.airborne || !missionOf(game).crew) {
    return;
  }

  const side = raider.facing * Math.sign(raider.walkDirection);
  const faceX = faceAhead(game.terrain, raider, side, AT_IT);
  if (faceX !== null && !hopsOver(game, raider, faceX)) {
    standStill(raider);
  }
}
