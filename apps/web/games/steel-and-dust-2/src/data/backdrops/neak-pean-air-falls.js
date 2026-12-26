import { frames } from './neak-pean-air-kit.js';

// a fall out of a mouth (scripts/np_water_falls.py), its left top corner at (`x`, `y`) and `wide` across:
// threads that run down to row `to` or to the water, their crest on the lip, their foot where they strike
export const fallOf = (
  name,
  { x, y, wide, to, speed = 2, phase = 0, crest = true, ...options },
) => ({
  frames: [name],
  period: 1,
  phase,
  x: x + (wide >> 1),
  y,
  fall: {
    to,
    speed,
    lip: crest ? { frames: frames(`${name}-lip`, 2), period: 11, sink: 3 } : null,
    foam: { frames: frames(`${name}-foot`, 4), period: 6, sink: 4 },
    ...options,
  },
});
