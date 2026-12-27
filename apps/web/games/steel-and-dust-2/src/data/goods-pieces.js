// what flies off a road's goods as they are struck (goodsPieces.png, pk_goods_pieces.py): for each ware, in the order of its
// strip, three pieces from the largest down, each in eight turns and then the crumbs it goes in
const WARES = ['clay', 'glaze', 'krama', 'gourd', 'wood', 'staves', 'wicker', 'mats', 'cloth'];
const PIECE_SHAPES = 3;
export const PIECE_TURNS = 8;
const FRAMES_EACH = PIECE_TURNS + 1;
// for so many of its last ticks a piece is crumbs
export const PIECE_CRUMBS = 9;

export const GOODS_PIECES_SPRITE = {
  ...{ frameWidth: 14, frameHeight: 14, anchorX: 7, anchorY: 13 },
  ...{ frames: WARES.length * PIECE_SHAPES * FRAMES_EACH, ticks: 1 },
};

// what each frame of the road's sheet of breakables is made of (pkBreakables, whole)
const WARE_OF_LOOK = {
  ...{ 0: 'clay', 2: 'wood', 4: 'staves', 6: 'cloth', 8: 'glaze', 9: 'clay', 10: 'glaze' },
  ...{
    11: 'clay',
    12: 'krama',
    13: 'clay',
    14: 'gourd',
    16: 'wood',
    18: 'wood',
    20: 'mats',
    22: 'wicker',
  },
  // the painted goods, all red clay; a roped stone goes in splinters of its own brown
  ...{ 30: 'clay', 32: 'clay', 34: 'clay', 36: 'clay', 38: 'clay', 40: 'clay', 42: 'clay' },
  // the low pair before the lake's great face
  46: 'clay',
};

export const wareOf = (look) => WARE_OF_LOOK[look];

// a turn past the last is the crumbs
export const pieceFrame = ({ ware, shape, turn }) =>
  (WARES.indexOf(ware) * PIECE_SHAPES + shape) * FRAMES_EACH + turn;
