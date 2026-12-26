// the pit's foot breaking out as the hoist sets off, and the lake's water going down after it; its
// pictures are np_rides_pit.py's
import { playing } from './neak-pean-ride-parts.js';

// the tick the foot cracks, and how long each picture of it breaking stays
const CRACKS = 6;
const EVERY = 8;
const BREAKS = [0, 1, 2].map((step) => `ride/np-hoist-bed-${step}`);
const OPEN = CRACKS + BREAKS.length * EVERY;
// the wall's column the pit begins at, and the rows of the pools' own picture its foot stands on
const PIT = 282;
const OVER = -28;

// over the pools' picture and behind the cradle, keeping with the wall
const look = { join: true, drifts: 1 };
// where the painted spill hangs on the wall: its lip on the broken paving at the hole's right side, its
// foot on the old step under that
const SPILL = { x: 366, from: -8 };

export const hoistPit = (wallX) => [
  {
    name: BREAKS[0],
    frames: BREAKS,
    period: EVERY,
    x: wallX + PIT,
    from: OVER,
    ticks: [CRACKS, OPEN],
    ...look,
  },
  {
    name: 'ride/np-hoist-bed-3',
    x: wallX + PIT,
    from: OVER,
    ticks: [OPEN, Infinity],
    ...look,
  },
  playing('spill', {
    x: wallX + SPILL.x,
    from: SPILL.from,
    period: 5,
    ticks: [OPEN, Infinity],
    ...look,
  }),
];
