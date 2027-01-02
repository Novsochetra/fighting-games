import { GONG_MOVES } from '../../src/data/enemies/moves/gong-moves.js';
import { GRAVITY_WARDEN_MOVES } from '../../src/data/enemies/moves/gravity-warden-moves.js';
import { HANGER_MOVES } from '../../src/data/enemies/moves/hanger-moves.js';
import { KRUT_MOVES } from '../../src/data/enemies/moves/krut-moves.js';
import { PRESSURE_KING_MOVES } from '../../src/data/enemies/moves/pressure-king-moves.js';
import { QUARRY_MOVES } from '../../src/data/enemies/moves/quarry-moves.js';
import { HIVE_TITAN_MOVES } from '../../src/data/enemies/moves/hive-titan-moves.js';
import { SIEGE_BRUTE_MOVES } from '../../src/data/enemies/moves/siege-brute-moves.js';
import { PRISM_HUNTER_MOVES } from '../../src/data/enemies/moves/prism-hunter-moves.js';
import { SIGNAL_TYRANT_MOVES } from '../../src/data/enemies/moves/signal-tyrant-moves.js';
import { WALL_MOVES } from '../../src/data/enemies/moves/wall-moves.js';
import { SMOKE_MOVES } from '../../src/data/enemies/moves/smoke-moves.js';

// the moves of the raiders and bosses who came last, in the order they stand in ENEMY_MOVES
export const NEWEST_MOVES = [
  KRUT_MOVES,
  HIVE_TITAN_MOVES,
  WALL_MOVES,
  QUARRY_MOVES,
  GONG_MOVES,
  SMOKE_MOVES,
  HANGER_MOVES,
  GRAVITY_WARDEN_MOVES,
  SIGNAL_TYRANT_MOVES,
  PRESSURE_KING_MOVES,
  SIEGE_BRUTE_MOVES,
  PRISM_HUNTER_MOVES,
];
