// the raft's last yards: up inside the stone drum that stands in the lake behind the island's paving,
// cut open while it climbs; at the rim the water heaps up and goes over in a sheet, and behind that
// the drum closes and goes down out of the paving's arches. Its pictures are np_rides_drum.py's,
// np_zone_island_well.py's and np_water_overflow.py's
import { playing } from './neak-pean-ride-parts.js';

// on the island's screen: the row of the drum's rim, the paving's columns before it, and its water's
const DRUM = { row: 136, tall: 93, deep: 80 };
const PAVING = 8;
const INSIDE = 18;
// how many rows short of the island the tide stops in the shaft
export const WATER_FROM = 4;
// the tick the gush is out of the gate at: the hall floods with it, not before
export const FLOODS = 24;
// how the well's water plays, in the shaft and in the drum alike
export const STIRS = { count: 6, period: 10 };
const SPILLS = { from: 536, every: 5, looks: 13, row: 92, tall: 124 };
// the tick the falling sheet covers the whole of the drum's face
export const CLOSES = 561;
const SINKING = { every: 4, looks: 5 };
// the tick the arches stand open again, the raft behind the paving's face
export const OPENS = CLOSES + SINKING.every * SINKING.looks;
// how much of the paving stands over the lake's line
export const PAVING_FACE = 32;

// the tree's trunk on the island's screen (np_zone_island_pedestals.py)
export const TRUNK = { name: 'dress/is-tree-bole-0', row: 92, tall: 44, ticks: [CLOSES, Infinity] };

// a picture whose head stands at `row` of the island's screen, `travel` the ride's whole way
const onIsland = (travel, row, tall) => ({ from: travel - row - tall, parallax: 1 });

const overflow = (travel) =>
  Array.from({ length: SPILLS.looks }, (_, look) => {
    const from = SPILLS.from + look * SPILLS.every;

    return {
      name: `ride/np-overflow-${look}`,
      x: 0,
      ...onIsland(travel, SPILLS.row, SPILLS.tall),
      ticks: [from, look === SPILLS.looks - 1 ? Infinity : from + SPILLS.every],
      front: true,
    };
  });

const behindArches = (travel, name, tall, ticks) => ({
  name: `ride/np-well-${name}`,
  x: PAVING,
  ...onIsland(travel, DRUM.row, tall),
  ticks,
  front: true,
});

const sinking = (travel) =>
  Array.from({ length: SINKING.looks }, (_, look) => {
    const from = CLOSES + look * SINKING.every;

    return behindArches(travel, `sinks-${look}`, DRUM.deep, [from, from + SINKING.every]);
  });

// `water` is how the tide lies on the screen (neak-pean-well.js): the column is the same water
export const wellHead = (travel, water) => [
  {
    name: 'ride/np-well-drum',
    x: 0,
    ...onIsland(travel, DRUM.row, DRUM.tall),
    ticks: [0, CLOSES],
    join: true,
  },
  playing('column', {
    x: INSIDE,
    ...STIRS,
    ...water,
    ceiling: -DRUM.deep,
    // the well's own water goes on under it
    sill: WATER_FROM,
    // from the tick the tide begins, so the two play as one
    ticks: [FLOODS, CLOSES],
  }),
  // the broken courses at both sides of the opening, before the water that stands in it
  {
    name: 'ride/np-well-jambs',
    x: 0,
    ...onIsland(travel, DRUM.row, DRUM.tall),
    ticks: [0, CLOSES],
    front: true,
  },
  ...sinking(travel),
  behindArches(travel, 'face', PAVING_FACE, [OPENS, Infinity]),
  // the great tree stands before the raft as soon as the falling sheet hides it there
  {
    name: TRUNK.name,
    x: 0,
    ...onIsland(travel, TRUNK.row, TRUNK.tall),
    ticks: TRUNK.ticks,
    front: true,
  },
  ...overflow(travel),
];
