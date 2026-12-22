import { layBehind } from './stretch-behind.js';
import { stretchCanvas } from './stretch-canvas.js';

// what is behind a stretch's ground, on its own: laid only once a brick falls out and shows it
function behindOf(tiles, laid) {
  if (!laid.behindCanvas) {
    const { canvas, context } = stretchCanvas(tiles, laid.behind.stretch, laid.height);
    layBehind(context, laid.behind);
    laid.behindCanvas = canvas;
  }

  return laid.behindCanvas;
}

export function drawWallHoles(context, { holes = [], stretch, tiles, laid }) {
  for (const { x, y, width, height } of holes) {
    if (x >= stretch.from && x < stretch.to) {
      const behind = behindOf(tiles, laid);
      context.drawImage(behind, x - stretch.from, y, width, height, x, y, width, height);
    }
  }
}
