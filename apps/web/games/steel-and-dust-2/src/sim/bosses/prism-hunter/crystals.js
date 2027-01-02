import { CAGE } from '../../../data/enemies/prism-hunter-beats.js';
import { CRYSTALS } from '../../../data/enemies/prism-hunter-places.js';

const { tall, order } = CRYSTALS;
const FROM_HIM = 24;

// how far to the side each is painted, and by how many ticks its crack is ahead of its neighbour's: a row in step looks
// like a pattern
const ASIDE = [0, 3, -2, 1, -3, 2, -1];
const AHEAD = [0, 9, 3, 12, 6];

export function crystalsAt(bars, { from, shift }) {
  return bars.map((x, i) => {
    const kind = order[(i + shift) % order.length];

    return {
      ...{ x, kind, tall: tall[kind], facing: (i + shift) % 3 === 0 ? -1 : 1 },
      ...{ aside: ASIDE[(i + shift) % ASIDE.length], ahead: AHEAD[(i + shift) % AHEAD.length] },
      waits: Math.round((Math.abs(x - from) / FROM_HIM) * CAGE.apart),
    };
  });
}
