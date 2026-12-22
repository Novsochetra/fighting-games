import { LETTERS, LETTER_ROWS } from '../art/letters.js';

const readGlyph = (code) => {
  const width = Number(code[0]);
  const rows = [...code.slice(1)].map((digit) => {
    const bits = parseInt(digit, 32);

    return Array.from({ length: width }, (_, column) => (bits >> (width - 1 - column)) & 1);
  });

  return { width, rows };
};

const dotOf = (rows, x, y) => rows[y]?.[x] ?? 0;

// Doubles a letter and rounds its steps on the way (Scale2x), so big letters have cut corners
// and not stairs.
function double({ width, rows }) {
  const grown = Array.from({ length: rows.length * 2 }, () => Array(width * 2).fill(0));

  rows.forEach((row, y) =>
    row.forEach((dot, x) => {
      const [up, down] = [dotOf(rows, x, y - 1), dotOf(rows, x, y + 1)];
      const [left, right] = [dotOf(rows, x - 1, y), dotOf(rows, x + 1, y)];
      const isEdge = up !== down && left !== right;
      grown[y * 2][x * 2] = isEdge && left === up ? up : dot;
      grown[y * 2][x * 2 + 1] = isEdge && up === right ? right : dot;
      grown[y * 2 + 1][x * 2] = isEdge && left === down ? left : dot;
      grown[y * 2 + 1][x * 2 + 1] = isEdge && down === right ? right : dot;
    }),
  );

  return { width: width * 2, rows: grown };
}

// Halves of a letter drawn at four or six times its size come out as a clean three.
function enlarge(glyph, size) {
  if (size === 1) {
    return glyph;
  }

  if (size % 2 === 0) {
    return double(enlarge(glyph, size / 2));
  }

  const wide = double(double(glyph));
  const scale = 4 / size;
  const pick = (value) => Math.floor((value + 0.5) * scale);

  return {
    width: glyph.width * size,
    rows: Array.from({ length: LETTER_ROWS * size }, (_, y) =>
      Array.from({ length: glyph.width * size }, (_unused, x) =>
        dotOf(wide.rows, pick(x), pick(y)),
      ),
    ),
  };
}

function runsOf(rows) {
  const runs = [];

  rows.forEach((row, y) => {
    let start = -1;
    [...row, 0].forEach((dot, x) => {
      if (dot && start < 0) {
        start = x;
      } else if (!dot && start >= 0) {
        runs.push([start, y, x - start]);
        start = -1;
      }
    });
  });

  return runs;
}

const glyphs = new Map();

export function glyphOf(letter, size) {
  const key = `${letter}${size}`;
  if (!glyphs.has(key)) {
    const { width, rows } = enlarge(readGlyph(LETTERS[letter] ?? LETTERS['?']), size);
    glyphs.set(key, { width, runs: runsOf(rows) });
  }

  return glyphs.get(key);
}
