import { inBlack } from './crew-timing.js';
import { inReckoning } from './storm-timing.js';

const BLACK_OUTS = { breakspin: inBlack, redstorm: inReckoning };

// the ticks of an ultimate in which its night hides all but the fighters
export const isBlackedOut = (heroId, time) => Boolean(BLACK_OUTS[heroId]?.(time));
