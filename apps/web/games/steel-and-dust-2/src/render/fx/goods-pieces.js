import { WORLD_SIZE } from '../../data/fx-sprites.js';
import { PIECE_CRUMBS, PIECE_TURNS, pieceFrame } from '../../data/goods-pieces.js';
import { drawFxFrame } from './fx-sheets.js';

const TURN_TICKS = 4;
const HALF_TURN = PIECE_TURNS / 2;

function turnOf({ resting, turn, vx, life }) {
  if (life < PIECE_CRUMBS) {
    return PIECE_TURNS;
  }

  if (resting) {
    return turn < HALF_TURN ? 0 : HALF_TURN;
  }

  const turned = Math.floor(life / TURN_TICKS) * (vx < 0 ? 1 : -1);

  return (((turn + turned) % PIECE_TURNS) + PIECE_TURNS) % PIECE_TURNS;
}

export function drawGoodsPiece(painter, particle, sheets) {
  const { ware, shape, x, y } = particle;
  const frame = pieceFrame({ ware, shape, turn: turnOf(particle) });
  drawFxFrame(painter, sheets, { name: 'goodsPieces', frame, x, y, scale: WORLD_SIZE });
}
