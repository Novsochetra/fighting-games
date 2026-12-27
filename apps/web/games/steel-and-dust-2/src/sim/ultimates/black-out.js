import { inBlack } from './crew-timing.js';
import { inCyclone } from './cyclone-timing.js';
import { inReckoning } from './storm-timing.js';
import { inThunder } from './thunder-timing.js';

const BLACK_OUTS = {
  breakspin: inBlack,
  redstorm: inReckoning,
  thundermaster: inThunder,
  bluetiger: inCyclone,
};

// the ticks of an ultimate in which its night hides all but the fighters
export const isBlackedOut = (heroId, time) => Boolean(BLACK_OUTS[heroId]?.(time));
