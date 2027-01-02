import { GRAVITY_WARDEN_KIT } from '../../../data/enemies/boss-kits/gravity-warden.js';
import { duelMoves } from '../duel-moves.js';

export const { nextMove, playNext } = duelMoves(GRAVITY_WARDEN_KIT);
