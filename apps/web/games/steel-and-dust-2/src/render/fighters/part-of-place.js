import { isPartOfWall } from '../../sim/wall/stone-frames.js';
import { isGone } from '../wall/homeward.js';
import { drawHiveTitanOver, isHiveTitan } from './hive-titan/draw-hive-titan.js';

// one who belongs to the place is drawn with it: the Hive Titan in parts of his own, a soldier still in the wall
// with it (wall-places.js), and one gone as light not at all. Whether he was one of them
export function drawPartOfPlace(painter, { game, view, fighter, cameraX }) {
  if (isHiveTitan(fighter)) {
    drawHiveTitanOver(painter, { game, view, boss: fighter, cameraX });

    return true;
  }

  return isPartOfWall(fighter) || isGone(fighter);
}
