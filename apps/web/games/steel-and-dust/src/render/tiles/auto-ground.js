import { ODD_STONE, autoCellOf, edgeOf, fillOf } from './auto-cells.js';
import { drawDepthShade } from './auto-depth.js';
import { HALF } from './auto-grid.js';
import { keepOver } from './auto-over.js';
import { halfPieces } from './auto-pieces.js';
import { TILE, tileHash } from './tile-cells.js';

// a half row is one piece's upper or lower half, or two quarters where an inner corner is cut; an
// odd stone takes its variant from what is left of the seed past the one in six
function drawHalf(context, atlas, { pieces, seed, x, y, oddStones }) {
  const offset = pieces.lower ? HALF : 0;
  const cellOf = (piece) => {
    const laid = fillOf(piece, seed, oddStones);

    return autoCellOf(laid, laid === piece ? seed : Math.floor(seed / ODD_STONE));
  };

  if (pieces.left === pieces.right) {
    const { sx, sy } = cellOf(pieces.left);
    context.drawImage(atlas, sx, sy + offset, TILE, HALF, x, y, TILE, HALF);

    return;
  }

  [pieces.left, pieces.right].forEach((piece, side) => {
    const { sx, sy } = cellOf(piece);
    const across = side * HALF;
    context.drawImage(atlas, sx + across, sy + offset, HALF, HALF, x + across, y, HALF, HALF);
  });
}

function drawCell(context, { layer, index, row, material }, over) {
  const { image: atlas, oddStones, edgePieces } = material;
  const picked = halfPieces(layer, index, row);
  const pieces = {
    ...picked,
    left: edgeOf(picked.left, edgePieces),
    right: edgeOf(picked.right, edgePieces),
  };

  const column = layer.first + index;
  const [x, y] = [column * TILE, row * HALF];
  const seed = tileHash(column, picked.course.top * HALF);

  drawHalf(context, atlas, { pieces, seed, x, y, oddStones });
  keepOver(over, { layer, index, row, pieces }, { atlas, seed, x, y });
}

function drawColumn(context, { layer, index, atlases }, over) {
  for (let row = 0; row < layer.rows; row++) {
    const material = atlases[layer.data[row * layer.columns + index]];
    if (material) {
      drawCell(context, { layer, index, row, material }, over);
    }
  }
}

// a stretch laid from its grid of materials (auto-grid.js), each cell's piece picked from its
// neighbours, its ground eased into shade with depth, then the lips on its tops and what hangs
// under its undersides over all of it, so a lip hangs over the face of the step beside it
export function drawAutoGround(context, { layer, terrain, atlases, shading }) {
  const over = [];
  for (let index = 1; index < layer.columns - 1; index++) {
    drawColumn(context, { layer, index, atlases }, over);
  }

  drawDepthShade(context, { layer, terrain, shading });

  over.forEach(({ atlas, piece, seed, x, y }) => {
    const { sx, sy } = autoCellOf(piece, seed);
    context.drawImage(atlas, sx, sy, TILE, TILE, x, y, TILE, TILE);
  });
}
