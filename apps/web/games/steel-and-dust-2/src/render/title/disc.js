import { drawStamped } from '../stamps.js';

function drawDiscRows(context, left, top, radius) {
  for (let dy = -radius; dy <= radius; dy++) {
    const half = Math.round(Math.sqrt(radius * radius - dy * dy));
    context.fillRect(left + radius - half, top + radius + dy, half * 2 + 1, 1);
  }
}

// the rows never overlap, so one stamp laid down at a halo's alpha lights the painting as they did
export function drawDisc(painter, { x, y, radius }) {
  drawStamped(painter, {
    key: `disc|${radius}|${painter.color}`,
    x: Math.round(x) - radius,
    y: Math.round(y) - radius,
    width: radius * 2 + 1,
    height: radius * 2 + 1,

    draw: (context, left, top) => {
      context.fillStyle = painter.color;
      drawDiscRows(context, left, top, radius);
    },
  });
}
