import { drawFloodOnWalls } from '../scene/clear-water/draw-water.js';
import { drawBeats } from './beat.js';
import { drawWallPlaces } from './wall-places.js';

export function drawOnWalls(painter, flooded) {
  const { game, view, cameraX } = flooded;
  drawFloodOnWalls(painter, flooded);
  drawWallPlaces(painter, { game, view, cameraX });
  drawBeats(painter, game);
}
