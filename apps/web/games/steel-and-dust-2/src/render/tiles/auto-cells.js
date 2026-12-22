import { CELLS, TILE } from './tile-cells.js';

// an autotile kit is one atlas of 16 x 16 cells, eight to a row, cut from one painted block of its
// material: [row, first column, how many] for each piece, its variants side by side; a stone kit
// keeps a row of odd stones (`c2`: lichen, a chip, a crack, half and narrow stones), and a kit may
// keep two rows of edge pieces past it (rows 9 and 10)
export const AUTO_CELLS = {
  lipL: [0, 0, 1],
  lip: [0, 1, 4],
  lipR: [0, 5, 1],
  lipOne: [0, 6, 1],
  tl: [1, 0, 1],
  t: [1, 1, 4],
  tr: [1, 5, 1],
  colT: [1, 6, 1],
  single: [1, 7, 1],
  l: [2, 0, 2],
  innerTL: [2, 2, 1],
  innerTR: [2, 3, 1],
  innerBL: [2, 4, 1],
  innerBR: [2, 5, 1],
  r: [2, 6, 2],
  c: [3, 0, 8],
  bl: [4, 0, 1],
  b: [4, 1, 4],
  br: [4, 5, 1],
  colB: [4, 6, 1],
  colM: [4, 7, 1],
  capL: [5, 0, 1],
  capM: [5, 1, 4],
  capR: [5, 5, 1],
  hang: [6, 0, 8],
  back: [7, 0, 8],
  c2: [8, 0, 8],
  halfL: [9, 0, 1],
  halfM: [9, 1, 4],
  halfR: [9, 5, 1],
  halfOne: [9, 6, 1],
  riserL: [10, 0, 2],
  riserR: [10, 2, 2],
};

// a kit cut before its edge rows (row 9: free treads half a block tall, painted in their cells'
// top halves; row 10: the top course over a drop of half a block) lays them from its full pieces
const BEFORE_EDGES = {
  halfL: 'capL',
  halfM: 'capM',
  halfR: 'capR',
  halfOne: 'single',
  riserL: 'tl',
  riserR: 'tr',
};

export const edgeOf = (piece, edgePieces) => (edgePieces ? piece : (BEFORE_EDGES[piece] ?? piece));

export function autoCellOf(piece, seed) {
  const [row, first, count] = AUTO_CELLS[piece];

  return { sx: (first + (seed % count)) * TILE, sy: row * TILE };
}

// a kit with odd stones (`oddStones`: stained, chipped, lichened, cracked) lays one fill in six
// from them, by the cell's seed, its plain fills the rest
export const ODD_STONE = 6;

export function fillOf(piece, seed, oddStones) {
  return oddStones && piece === 'c' && seed % ODD_STONE === 0 ? 'c2' : piece;
}

// what each piece of the older kits' layout is in an autotile kit, so a ride, a falling block or a
// back wall that asks a zone's kit for an older piece gets the same stone; a back wall takes the
// kit's own fill, its joints at full contrast, and calms them in the kit's shade (auto-backs.js)
const OLDER_PIECES = {
  top: 't',
  fill: 'c',
  fill1: 'c',
  fill2: 'c',
  deep: 'c',
  capL: 'tl',
  capR: 'tr',
  faceL: 'l',
  faceR: 'r',
  innerL: 't',
  innerR: 't',
  under: 'b',
  underL: 'bl',
  underR: 'br',
  hang: 'hang',
  half: 't',
  ledgeL: 'capL',
  ledgeM: 'capM',
  ledgeR: 'capR',
  back: 'c',
};

export const layCell = (context, atlas, { piece, variant, x, y }) => {
  const { sx, sy } = autoCellOf(piece, variant);
  context.drawImage(atlas, sx, sy, TILE, TILE, x, y, TILE, TILE);
};

export function olderLayout(createCanvas, atlas, lay = layCell) {
  const canvas = createCanvas(atlas.width, atlas.height);
  const context = canvas.getContext('2d');
  context.imageSmoothingEnabled = false;

  for (const [older, piece] of Object.entries(OLDER_PIECES)) {
    const [row, first, count] = CELLS[older];
    for (let variant = 0; variant < count; variant++) {
      lay(context, atlas, { piece, variant, x: (first + variant) * TILE, y: row * TILE });
    }
  }

  return canvas;
}
