import { SIEGE_BRUTE_KIT } from '../../../data/enemies/boss-kits/siege-brute.js';
import { duelMoves } from '../duel-moves.js';

export const { nextMove, playNext } = duelMoves(SIEGE_BRUTE_KIT);
