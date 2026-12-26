import {
  drawFloodBack as drawSiltBack,
  drawFloodBefore as drawSiltBefore,
  drawFloodBehind as drawSiltBehind,
  drawFloodOnWalls as drawSiltOnWalls,
} from '../flood/draw-flood.js';
import { drawBack, drawBefore, drawBehind, drawFront, drawOnWalls } from './draw-clear.js';

const isClear = ({ game, art }) => Boolean(art?.clear && game.terrain.floods);

const eitherOf = (drawSilt, drawClear) => (painter, scene) =>
  (isClear(scene) ? drawClear : drawSilt)(painter, scene);

export const drawFloodBehind = eitherOf(drawSiltBehind, drawBehind);
export const drawFloodOnWalls = eitherOf(drawSiltOnWalls, drawOnWalls);
export const drawFloodBefore = eitherOf(drawSiltBefore, drawBefore);
// on a ride the zones' own bands bring their water with them, and the far water would hang still
export const drawFloodBack = eitherOf(drawSiltBack, (painter, scene) => {
  if (!scene.riding) {
    drawBack(painter, scene);
  }
});

// silt lies no nearer than the road
export function drawFloodNear(painter, scene) {
  if (isClear(scene)) {
    drawFront(painter, scene);
  }
}
