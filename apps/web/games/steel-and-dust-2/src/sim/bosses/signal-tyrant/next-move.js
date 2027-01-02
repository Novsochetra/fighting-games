import { SIGNAL_TYRANT_KIT } from '../../../data/enemies/boss-kits/signal-tyrant.js';
import { duelMoves } from '../duel-moves.js';

export const { nextMove, playNext } = duelMoves(SIGNAL_TYRANT_KIT);
