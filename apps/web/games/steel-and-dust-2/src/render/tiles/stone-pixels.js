// a copy of part of a laid picture, kept on the CPU to be read, so the picture itself, drawn every
// frame, stays on the GPU
export function stoneCopy(source, { createCanvas, box }) {
  const { x, y, width, height } = box;
  const canvas = createCanvas(width, height);
  const context = canvas.getContext('2d', { willReadFrequently: true });
  context.drawImage(source, x, y, width, height, 0, 0, width, height);

  return { canvas, context, pixels: context.getImageData(0, 0, width, height) };
}

// the part of a box in the world that lies on the stretch's picture, or null
export function boxOnStretch({ from, to, top, bottom }, { stretch, height }) {
  const left = Math.max(Math.floor(from), stretch.from);
  const right = Math.min(Math.ceil(to), stretch.to);
  const [high, low] = [Math.max(0, Math.floor(top)), Math.min(height, Math.ceil(bottom))];
  if (right <= left || low <= high) {
    return null;
  }

  return { x: left - stretch.from, y: high, width: right - left, height: low - high };
}
