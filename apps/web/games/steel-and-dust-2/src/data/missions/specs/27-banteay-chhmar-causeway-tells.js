import { hideIn } from '../ambushes.js';

export const SHEETED = ['cz-hide-sheeted', { width: 50, height: 50 }];

const SMALL_MYNA = {
  sprite: 'cz-myna',
  period: 110,
  twitch: 8,
  glintRange: 120,
  burst: 'leaves',
  flush: 'cz-myna-flight',
  flushTicks: 4,
  flushRise: 0.8,
  flushAway: 1.5,
  // under the status bars, so it leaves by the side
  flushCeiling: 56,
  flees: true,
};

export const hideByMyna = (kinds, at) => hideIn(kinds, { cover: at, tell: SMALL_MYNA });
