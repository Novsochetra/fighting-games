import { halfPieces } from '../../src/render/tiles/auto-pieces.js';

// a grid drawn as text, a half block a row: '.' open, '#' the zone's own material, 'b' another;
// whole blocks start on its odd rows (`phase` 1), as the world's do
export function layerOf(text, phase = 1) {
  const rows = text
    .trim()
    .split('\n')
    .map((row) => row.trim());
  const tiles = { '.': 0, '#': 1, b: 2 };

  return {
    tileSize: 16,
    columns: rows[0].length,
    rows: rows.length,
    phase,
    data: rows.flatMap((row) => [...row].map((char) => tiles[char])),
  };
}

// the piece of a half row: one, or its left and right quarters where they differ, and its half
export const piece = (layer, column, row) => {
  const { left, right, lower } = halfPieces(layer, column, row);

  return left === right ? [left, lower] : [left, right, lower];
};
