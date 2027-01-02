import { normalizeMoves } from '../moves/define-move.js';
import { AP_MOVES } from './moves/ap-moves.js';
import { COBRA_MOVES } from './moves/cobra-moves.js';
import { COLOSSUS_MOVES } from './moves/colossus-moves.js';
import { DJINN_MOVES } from './moves/djinn-moves.js';
import { FALSE_NAGA_MOVES } from './moves/false-naga-moves.js';
import { FURNACE_MOVES } from './moves/furnace-moves.js';
import { GNOLL_MOVES } from './moves/gnoll-moves.js';
import { GONG_MOVES } from './moves/gong-moves.js';
import { GRAVITY_WARDEN_MOVES } from './moves/gravity-warden-moves.js';
import { PRESSURE_KING_MOVES } from './moves/pressure-king-moves.js';
import { GUARDIAN_MOVES } from './moves/guardian-moves.js';
import { HEAP_MOVES } from './moves/heap-moves.js';
import { HANGER_MOVES } from './moves/hanger-moves.js';
import { IRONHORN_MOVES } from './moves/ironhorn-moves.js';
import { JUNGLE_MOVES } from './moves/jungle-moves.js';
import { KHAN_MOVES } from './moves/khan-moves.js';
import { KHLA_MOVES } from './moves/khla-moves.js';
import { KHLENG_MOVES } from './moves/khleng-moves.js';
import { KRUT_MOVES } from './moves/krut-moves.js';
import { MELEE_MOVES } from './moves/melee-moves.js';
import { OX_MOVES } from './moves/ox-moves.js';
import { NAGA_MOVES } from './moves/naga-moves.js';
import { PAIR_MOVES } from './moves/pair-moves.js';
import { PHARAOH_MOVES } from './moves/pharaoh-moves.js';
import { PHEH_MOVES } from './moves/pheh-moves.js';
import { PROW_MOVES } from './moves/prow-moves.js';
import { QUARRY_MOVES } from './moves/quarry-moves.js';
import { QUEEN_MOVES } from './moves/queen-moves.js';
import { RAIDER_MOVES } from './moves/raider-moves.js';
import { RANGED_MOVES } from './moves/ranged-moves.js';
import { HIVE_TITAN_MOVES } from './moves/hive-titan-moves.js';
import { RIVER_MOVES } from './moves/river-moves.js';
import { SINGHA_MOVES } from './moves/singha-moves.js';
import { SIEGE_BRUTE_MOVES } from './moves/siege-brute-moves.js';
import { SIGNAL_TYRANT_MOVES } from './moves/signal-tyrant-moves.js';
import { TEMPLE_MOVES } from './moves/temple-moves.js';
import { WALL_MOVES } from './moves/wall-moves.js';
import { YEAK_MOVES } from './moves/yeak-moves.js';
import { SMOKE_MOVES } from './moves/smoke-moves.js';

export const ENEMY_MOVES = normalizeMoves({
  ...RAIDER_MOVES,
  ...MELEE_MOVES,
  ...RANGED_MOVES,
  ...KHAN_MOVES,
  ...COLOSSUS_MOVES,
  ...IRONHORN_MOVES,
  ...COBRA_MOVES,
  ...QUEEN_MOVES,
  ...GNOLL_MOVES,
  ...DJINN_MOVES,
  ...FURNACE_MOVES,
  ...PHARAOH_MOVES,
  ...OX_MOVES,
  ...GUARDIAN_MOVES,
  ...NAGA_MOVES,
  ...KHLA_MOVES,
  ...KHLENG_MOVES,
  ...JUNGLE_MOVES,
  ...TEMPLE_MOVES,
  ...PHEH_MOVES,
  ...RIVER_MOVES,
  ...YEAK_MOVES,
  ...SINGHA_MOVES,
  ...PAIR_MOVES,
  ...HEAP_MOVES,
  ...AP_MOVES,
  ...PROW_MOVES,
  ...FALSE_NAGA_MOVES,
  ...KRUT_MOVES,
  ...HIVE_TITAN_MOVES,
  ...WALL_MOVES,
  ...QUARRY_MOVES,
  ...GONG_MOVES,
  ...SMOKE_MOVES,
  ...HANGER_MOVES,
  ...GRAVITY_WARDEN_MOVES,
  ...SIGNAL_TYRANT_MOVES,
  ...PRESSURE_KING_MOVES,
  ...SIEGE_BRUTE_MOVES,
});
