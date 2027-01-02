import { RENDER_SCALE, VIEW_HEIGHT, VIEW_WIDTH } from '../../../../src/config.js';
import { clamp } from '../../../../src/lib/math.js';

const LINE = 2;

// the part of the game's screen that is shown, in its own units: all of it, or a part round `center`
export function partShown({ zoom, center }) {
  const width = VIEW_WIDTH / zoom;
  const height = VIEW_HEIGHT / zoom;

  return {
    x: Math.round(clamp(center.x - width / 2, 0, VIEW_WIDTH - width)),
    y: Math.round(clamp(center.y - height / 2, 0, VIEW_HEIGHT - height)),
    width,
    height,
  };
}

function drawBoxes(context, { boxes, part, colors }) {
  const size = context.canvas.width / part.width;
  context.lineWidth = LINE;
  for (const { kind, box } of boxes) {
    context.strokeStyle = colors[kind];
    context.strokeRect(
      (box.x - part.x) * size,
      (box.y - part.y) * size,
      box.width * size,
      box.height * size,
    );
  }
}

// one pixel of the art is a whole number of this canvas's, at every zoom
export function drawScreen(canvas, { image, boxes, part, colors }) {
  const context = canvas.getContext('2d');
  context.imageSmoothingEnabled = false;
  context.drawImage(
    image,
    ...[part.x, part.y, part.width, part.height].map((value) => value * RENDER_SCALE),
    ...[0, 0, canvas.width, canvas.height],
  );
  drawBoxes(context, { boxes, part, colors });
}
