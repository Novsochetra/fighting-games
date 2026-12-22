import { LETTER_ROWS } from '../art/letters.js';
import { glyphOf } from './glyphs.js';

const lettersOf = (words) => [...String(words).toUpperCase()];

const gapOf = ({ size = 1, gap = 1 }) => size * gap;

export const heightOf = (size) => LETTER_ROWS * size;

export function widthOf(words, style = {}) {
  const { size = 1 } = style;
  const letters = lettersOf(words);
  const widths = letters.reduce((sum, letter) => sum + glyphOf(letter, size).width, 0);

  return widths + Math.max(0, letters.length - 1) * gapOf(style);
}

const SHARE_BEFORE = { left: 0, center: 0.5, right: 1 };

function eachRun(words, { x, y }, style, draw) {
  const { size = 1, align = 'left' } = style;
  let left = Math.round(x - widthOf(words, style) * SHARE_BEFORE[align]);

  for (const letter of lettersOf(words)) {
    const { width, runs } = glyphOf(letter, size);
    runs.forEach(([start, row, length]) => draw(left + start, Math.round(y) + row, length, row));
    left += width + gapOf(style);
  }
}

// The smallest letters stand one dot apart, which is all taken by an edge: they stand wider then.
const spacedFor = (style, edge) => (edge && (style.size ?? 1) === 1 ? { gap: 2, ...style } : style);

export function write(pixels, words, { x, y, color, edge, ...rest }) {
  const place = { x, y };
  const style = spacedFor(rest, edge);
  if (edge) {
    const reach = style.edgeSize ?? 1;
    eachRun(words, place, style, (left, row, length) =>
      pixels.box([left - reach, row - reach, length + reach * 2, 1 + reach * 2], edge),
    );
  }

  eachRun(words, place, style, (left, row, length) => pixels.run(left, row, length, color));
}

export function writeRamp(pixels, words, { x, y, colors, ...style }) {
  const last = heightOf(style.size) - 1;

  eachRun(words, { x, y }, style, (left, row, length, at) => {
    const place = (at / last) * (colors.length - 1);
    const step = Math.min(colors.length - 2, Math.floor(place));
    pixels.run(left, row, length, colors[step]);
    pixels.shade([left, row, length, 1], { color: colors[step + 1], density: place - step });
  });
}

export function wrapWords(words, width, style = {}) {
  const lines = [''];

  for (const word of String(words).split(' ')) {
    const last = lines[lines.length - 1];
    const longer = last ? `${last} ${word}` : word;
    if (last && widthOf(longer, style) > width) {
      lines.push(word);
    } else {
      lines[lines.length - 1] = longer;
    }
  }

  return lines;
}

export function writeLines(pixels, words, { width, gap = 4, ...place }) {
  const lines = wrapWords(words, width, place);
  const step = heightOf(place.size ?? 1) + gap;
  lines.forEach((line, i) => write(pixels, line, { ...place, y: place.y + i * step }));

  return lines.length * step;
}
