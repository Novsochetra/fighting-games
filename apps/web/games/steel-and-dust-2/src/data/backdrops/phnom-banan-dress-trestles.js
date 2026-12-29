import { still } from './phnom-banan-dress-make.js';

// a picture goes down to the screen's foot, this far under the road's own line
const FOOT = 32;

const NAMES = `trestle-32-40 trestle-48-40 trestle-64-48 trestle-80-48 trestle-96-24 trestle-96-56
  trestle-112-56`;

// what stands under a span of the bamboo bridge, `trestle-<width of the span>-<rise of its deck>`: a
// picture hangs from the deck's own walk line, set by the middle of the span, and lies behind the
// posts at both its ends
export const PHNOM_BANAN_TRESTLES = Object.fromEntries(
  Object.keys(still(NAMES)).map((name) => {
    const rise = Number(name.split('-')[2]);

    return [name, { behind: true, sink: rise + FOOT }];
  }),
);
