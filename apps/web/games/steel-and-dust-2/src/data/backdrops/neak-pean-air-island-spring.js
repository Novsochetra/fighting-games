// the healing water once the False Naga lies still: it wells up under the sanctuary's door and runs down
// the stair, and out of the nagas' mouths, into the lake. Its pictures are np_zone_island_spring.py's,
// which prints where each lies: offsets from the zone's left wall, rows the screen's
import { frames } from './neak-pean-air-kit.js';

const RUNS = { count: 16, period: 2 };
const BREAKS = { count: 8, period: 7 };
const SPREADS = { count: 8, period: 13 };

const stream = (name, { count, period }, comes, at) => ({
  frames: frames(`dress/is-spring-${name}`, count),
  period,
  comes: { from: comes[0], ticks: comes[1] },
  ...at,
});

export const SPRING = {
  kind: 'npIsland',
  part: 'spring',
  plane: 'back',
  streams: [
    stream('rings', SPREADS, [64, 1], { x: 235, y: 131 }),
    stream('left', RUNS, [40, 26], { x: 140, y: 82 }),
    stream('right', RUNS, [46, 26], { x: 318, y: 82 }),
    stream('stair', RUNS, [12, 46], { x: 235, y: 78 }),
    stream('foam', BREAKS, [62, 1], { x: 227, y: 121 }),
  ],
};
