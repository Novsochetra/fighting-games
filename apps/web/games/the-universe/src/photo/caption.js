import { CAPTION_COLORS } from '../art/photo-colors.js';

const SITE = 'khmerarcade.games';
const FONT = "'Launch Plate', system-ui, sans-serif";

function write(context, text, { x, y, size, color, align = 'left' }) {
  Object.assign(context, { font: `${size}px ${FONT}`, fillStyle: color, textAlign: align });
  context.fillText(text, x, y);
}

function drawShade(context, { width, height }) {
  const shade = context.createLinearGradient(0, 0, 0, height);
  shade.addColorStop(0, CAPTION_COLORS.clear);
  shade.addColorStop(1, CAPTION_COLORS.shade);
  context.fillStyle = shade;
  context.fillRect(0, 0, width, height);
}

function drawMark(context, { x, y, size }) {
  const { ink, hot } = CAPTION_COLORS;

  [ink, ink, hot].forEach((color, i) => {
    const left = x + i * size * 0.42;
    context.fillStyle = color;
    context.beginPath();
    context.moveTo(left, y);
    context.lineTo(left + size * 0.24, y);
    context.lineTo(left + size * 0.44, y - size * 0.72);
    context.lineTo(left + size * 0.2, y - size * 0.72);
    context.fill();
  });
}

export function drawCaption(canvas, { place, era }) {
  const { width, height } = canvas;
  const context = canvas.getContext('2d');
  drawShade(context, canvas);

  const letter = height * 0.24;
  const edge = height * 0.3;
  const { ink, dim } = CAPTION_COLORS;

  const title = place.toUpperCase();
  write(context, title, { x: edge, y: height - edge - letter * 0.8, size: letter, color: ink });
  const mark = edge + context.measureText(title).width + letter * 0.4;
  drawMark(context, { x: mark, y: height - edge - letter * 0.8, size: letter });

  const small = { y: height - edge, size: letter * 0.52, color: dim };
  write(context, era, { ...small, x: edge });
  write(context, SITE, { ...small, x: width - edge, align: 'right' });
}

export function captionFor({ width, height }, words) {
  const canvas = new OffscreenCanvas(width, Math.round(Math.min(width, height) * 0.16));
  drawCaption(canvas, words);

  return canvas.transferToImageBitmap();
}
