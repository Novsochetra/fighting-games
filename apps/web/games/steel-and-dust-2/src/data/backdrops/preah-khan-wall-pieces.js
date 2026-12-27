import { LEFT_DECKS, LEFT_PIECES } from './preah-khan-wall-left-pieces.js';
import { WALL_LIFE, plays } from './preah-khan-wall-life.js';
import { RIGHT_PIECES } from './preah-khan-wall-right-pieces.js';

const STILL = [
  ...['great', 'hoist', 'stump', 'rampart', 'heap', 'breach'],
  ...['stair', 'ground', 'hook', 'stone', 'block'],
];

// the scaffold, the tunnel, the hoist and the ground they stand on, out of ChatGPT's paintings (`pk_wall_painted.py`)
const PAINTED = {
  ...Object.fromEntries(STILL.map((name) => [`painted-${name}`, { file: `wall/painted-${name}` }])),
  // the stone on the hoist's rope: still, a hand to the right, still, a hand to the left
  'painted-load': plays('wall/painted-load', [0, 1, 0, 2], 14),
  // the one oil lamp in the tunnel
  'painted-lamp': plays('wall/painted-lamp', [0, 1, 0, 2], 8),
};

export const WALL_DRESS = { ...PAINTED, ...LEFT_PIECES, ...RIGHT_PIECES, ...WALL_LIFE };

// `walk` is the picture's row the feet stand on
export const WALL_DECKS = {
  ...LEFT_DECKS,
  pkScaffold80: { file: 'wall/painted-scaffold', walk: 10 },
  pkLookout48: { file: 'wall/painted-lookout', walk: 16 },
  pkBridgeEnd16: { file: 'wall/bridge-end-16', walk: 24 },
  pkBridgeEnd32: { file: 'wall/bridge-end-32', walk: 24 },
};
