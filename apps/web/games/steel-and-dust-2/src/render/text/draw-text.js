import { COLORS } from '../../art/colors.js';
import { drawStamped } from '../stamps.js';
import { GLYPHS } from './glyphs.js';

export function textWidth(text, scale) {
  return text.length * 4 * scale - scale;
}

function drawGlyph(context, { glyph, index, x, y, scale, grow }) {
  const size = scale + grow * 2;
  for (let row = 0; row < 5; row++) {
    const bits = glyph[row];
    for (let column = 0; bits && column < 3; column++) {
      if (bits & (4 >> column)) {
        const left = x + (index * 4 + column) * scale;
        context.fillRect(left - grow, y + row * scale - grow, size, size);
      }
    }
  }
}

function drawGlyphs(context, { text, x, y, color, scale, grow }) {
  context.fillStyle = color;
  for (let index = 0; index < text.length; index++) {
    const glyph = GLYPHS[text[index]] || GLYPHS['?'];
    drawGlyph(context, { glyph, index, x, y, scale, grow });
  }
}

// the shadow and the letters stay two stamps, so a faded string blends exactly as two passes did
function drawRun(painter, { text, x, y, color, scale, grow = 0 }) {
  drawStamped(painter, {
    key: `text|${scale}|${color}|${grow}|${text}`,
    x: x - grow,
    y: y - grow,
    width: textWidth(text, scale) + grow * 2,
    height: 5 * scale + grow * 2,

    draw: (context, left, top) =>
      drawGlyphs(context, { text, x: left + grow, y: top + grow, color, scale, grow }),
  });
}

function alignedX(x, width, align) {
  if (align === 'center') {
    return x - Math.floor(width / 2);
  }

  return align === 'right' ? x - width : x;
}

// the 3x5 bitmap font; shadow null draws no shadow, undefined draws the default dark one. `edged`
// letters stand on a dark edge all round, for a picture behind them of their own colour
export function drawText(painter, value, { x, y, color, scale = 1, align, shadow, edged }) {
  const text = String(value).toUpperCase();
  const left = Math.round(alignedX(x, textWidth(text, scale), align));
  const top = Math.round(y);
  if (shadow !== null) {
    drawRun(painter, {
      text,
      x: left + scale,
      y: top + scale,
      color: shadow || COLORS.outline,
      scale,
    });
  }

  if (edged) {
    drawRun(painter, { text, x: left, y: top, color: COLORS.outline, scale, grow: 1 });
  }

  drawRun(painter, { text, x: left, y: top, color, scale });
}
