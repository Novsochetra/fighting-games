import { inStorm } from './blades-timing.js';
import { inStillness } from './blossom-timing.js';
import { inBlack } from './crew-timing.js';
import { inDark } from './cut-timing.js';
import { inCyclone } from './cyclone-timing.js';
import { inReckoning } from './storm-timing.js';
import { inThunder } from './thunder-timing.js';

const BLACK_OUTS = {
  angkor: inDark,
  breakspin: inBlack,
  redstorm: inReckoning,
  thundermaster: inThunder,
  bluetiger: inCyclone,
  nightviper: inStorm,
  blossomronin: inStillness,
};

// the ticks of an ultimate in which its night hides all but the fighters
export const isBlackedOut = (heroId, time) => Boolean(BLACK_OUTS[heroId]?.(time));
