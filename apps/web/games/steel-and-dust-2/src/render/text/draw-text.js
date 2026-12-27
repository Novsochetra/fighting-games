import { COLORS } from '../../art/colors.js';
import { drawStamped } from '../stamps.js';
import { GLYPHS } from './glyphs.js';

// how far a deep edge reaches under the letters, past what it reaches round them
const DEEP = 1;

export function textWidth(text, scale) {
  return text.length * 4 * scale - scale;
}

function drawGlyph(context, { glyph, index, x, y, scale, grow, deep }) {
  const size = scale + grow * 2;
  for (let row = 0; row < 5; row++) {
    const bits = glyph[row];
    for (let column = 0; bits && column < 3; column++) {
      if (bits & (4 >> column)) {
        const left = x + (index * 4 + column) * scale;
        context.fillRect(left - grow, y + row * scale - grow, size, size + deep);
      }
    }
  }
}

function drawGlyphs(context, { text, x, y, color, scale, grow = 0, deep = 0 }) {
  context.fillStyle = color;
  for (let index = 0; index < text.length; index++) {
    const glyph = GLYPHS[text[index]] || GLYPHS['?'];
    drawGlyph(context, { glyph, index, x, y, scale, grow, deep });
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

// letters and edge are one stamp here, so a letter that fades shows no edge through its strokes
function drawDeepEdged(painter, { text, x, y, color, scale }) {
  drawStamped(painter, {
    key: `deep|${scale}|${color}|${text}`,
    x: x - 1,
    y: y - 1,
    width: textWidth(text, scale) + 2,
    height: 5 * scale + 2 + DEEP,

    draw(context, left, top) {
      const letters = { text, x: left + 1, y: top + 1, scale };
      drawGlyphs(context, { ...letters, color: COLORS.outline, grow: 1, deep: DEEP });
      drawGlyphs(context, { ...letters, color });
    },
  });
}

function alignedX(x, width, align) {
  if (align === 'center') {
    return x - Math.floor(width / 2);
  }

  return align === 'right' ? x - width : x;
}

function drawPlain(painter, run, { shadow, edged }) {
  const { x, y, scale } = run;
  if (shadow !== null) {
    drawRun(painter, {
      ...run,
      x: x + scale,
      y: y + scale,
      color: shadow || COLORS.outline,
    });
  }

  if (edged) {
    drawRun(painter, { ...run, color: COLORS.outline, grow: 1 });
  }

  drawRun(painter, run);
}

// the 3x5 bitmap font; shadow null draws no shadow, undefined draws the default dark one. `edged`
// letters stand on a dark edge all round, for a picture behind them of their own colour; `edged: 'deep'`
// sets them in one a pixel deeper under them and no shadow, as a title card's, for words that lie on any sky
export function drawText(painter, value, { x, y, color, scale = 1, align, shadow, edged }) {
  const text = String(value).toUpperCase();
  const left = Math.round(alignedX(x, textWidth(text, scale), align));
  const run = { text, x: left, y: Math.round(y), color, scale };

  if (edged === 'deep') {
    drawDeepEdged(painter, run);
  } else {
    drawPlain(painter, run, { shadow, edged });
  }
}
