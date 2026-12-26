// the old well: the sluice's gate is hauled up, the water bursts from under it and carries the raft up
// past a lit side tunnel, carvings and candles into the island's noon, carp and one drone leaping
// beside it; its pictures are cut from the paintings by concepts/stages/neak-pean/scripts/np_rides.py
import { butterfly } from './neak-pean-air-life.js';
import { movers } from './neak-pean-air-kit.js';
import { leaps } from './neak-pean-leaps.js';
import { drownedFlame, flame, flicker, passing, pour } from './neak-pean-ride-parts.js';
import { PAVING_FACE, TRUNK, wellHead } from './neak-pean-well-head.js';
import { floodOf, noonOn, SLUICE } from './neak-pean-well-surge.js';

const HEIGHT = 860;
// the screen and the well between the Conduit and the island
const TRAVEL = 216 + HEIGHT;
// the water's line on the screen as the raft boards and as it lands, ten rows under its deck
const AFLOAT = { from: 178, to: 146 };
const RISE = (AFLOAT.to - AFLOAT.from) / TRAVEL;
// where on the wall, from its top, the flame of each niche's candle begins, and the lamp's in the side
// tunnel that the climb begins beside
const NICHES = [
  [148, 289],
  [233, 522],
  [248, 780],
];
// the bowl on its bracket, lit
const BOWL = [260, 262];
// the two slots water falls from to the raft's, [column, row, the tick it bursts]: the flood breaks the
// lower one loose a little after the gate's, the upper one once that has gone under
const SPOUTS = [
  [84, 350, 253],
  [84, 581, 34],
];

// a layer whose `row` stays level with the water, `up` rows of it over the line
const onWater = (up, tall) => ({ from: up - AFLOAT.from - tall, parallax: RISE, front: true });

// the climb's layers hang from their wall's foot, not its top
const onWall = (row, tall) => HEIGHT - row - tall;

// the light on the raft, handed over a step at a time (np_rides_raft.py): the well's day leaves
// it, the throat's dark takes it, and the noon comes down on it from the island
const NOON = 0.84;
// what its lamp gives off as the lake puts it out
const SMOKE = [4, 5, 6, 7].map((look) => `air-smoke-${look}`);
const RAFT_LIGHT = [
  ['raft-beam-2', 0.001, 4],
  ['raft-beam-1', 0.02, 2],
  ['raft-beam-0', 0.036, 2],
  ['raft', 0.052, 12],
  ['raft-deep', 0.26, 18],
  ['raft', 0.6, 4],
  ['raft-noon-0', 0.68, 4],
  ['raft-noon-1', 0.76, 4],
  ['raft-noon-2', NOON, 8],
];

// what its lamp warms of the wall behind it, brick by brick and never the joints between them, from the
// lintel over the sunlit chamber till the day over the throat is lighter than it
const LAMPLIGHT = {
  names: ['np-lamplight-0', 'np-lamplight-1', 'np-lamplight-0', 'np-lamplight-2'],
  at: [37, 14],
  size: [128, 88],
  // no more than this, or it burns the wall's joints away
  alpha: 0.7,
  blend: 'color-dodge',
  during: [0.125, 0.66],
};

// the wick of the candle in the throat's offering niche (np_rides_throat.py)
const NICHE = { x: 335, row: 163 };

// the well closes round the raft as it climbs: walls pass close at both sides, then comes the throat
// under the island, whose painted lake bed stays off the screen's foot but for a few rows as it fades
const THROAT = [
  passing('well-side-l', 0, 300),
  passing('well-side-r', 360, 300),
  {
    name: 'ride/np-well-throat',
    x: 0,
    from: onWall(-40, 340),
    front: true,
    fade: [0, 0, 0.993, 0.999],
  },
  flame(NICHE.x - 2, onWall(NICHE.row, 11), { front: true }),
];

export const NP_WELL = {
  carrier: {
    name: 'ride/np-raft-moored',
    top: 37,
    ropes: [],
    sway: { amount: 1, period: 120 },
    glows: [LAMPLIGHT],
    // the flood lifts its near end first and it rocks before it rises
    tilts: { amount: -5, ticks: [27, 104], every: 34 },
    // the gush strikes it; at the top the water lifts it over the rim
    bob: [
      { amount: 3, ticks: [24, 90] },
      { amount: -4, ticks: [546, 602], every: 28 },
    ],
    frames: flicker(RAFT_LIGHT),
    // the False Naga takes it down as it comes in under it: dragged out over the open lake (`drifts`, to
    // the right), its far end `tips` under the near one and it goes `rows` down behind the paving, seen
    // through the arches once it is `under` that many rows of its face; `rings` spread over it on the
    // lake's `line`, and its lamp goes out (`quench`)
    sinks: {
      after: 16,
      ticks: 96,
      rows: 118,
      tips: -16,
      drifts: -42,
      under: PAVING_FACE,
      line: 129,
      rings: [22, 56, 90],
      lit: NOON,
      quench: { from: 0.24, lamp: [20, 11], smoke: SMOKE, ticks: 9 },
      // the great tree's trunk, which the raft lies behind, and its roots over the paving's first stone
      grown: [
        { name: TRUNK.name, at: -24, y: TRUNK.row },
        { name: 'dress/is-tree-grip-0', at: -24, y: 118 },
      ],
    },
  },
  cue: 'light',
  cueFades: 26,
  // the sill of the lit side tunnel: the wall's row, and the raider's column in it as the raft lies in the chamber
  lurk: { row: 805, spots: [-18, -18], from: 0, rise: 0.001 },
  lotus: false,
  carryFronts: 'clear',
  daylight: false,
  // the paving before it, its arches open, drawn by raft-sinks.js once the island is reached
  opening: { curb: 'ride/np-well-curb' },
  ambient: [
    {
      kind: 'motes',
      plane: 'front',
      count: 18,
      drift: -0.2,
      top: 10,
      bottom: 180,
      during: [0.4, 1],
    },
    {
      ...movers('front', butterfly(96, 60), butterfly(268, 84, { kind: 'white', start: 90 })),
      during: [0.6, 1],
    },
  ],
  shaft: {
    height: HEIGHT,
    seams: false,
    water: AFLOAT,
    layers: [
      { name: 'ride/np-well-shaft', x: 0 },
      ...[...NICHES, BOWL].flatMap(([x, row]) => drownedFlame(x, row)),
      ...SPOUTS.flatMap((spout) => pour(...spout)),
      ...SLUICE,
      ...leaps(onWater(38, 46), onWater(46, 56)),
      ...floodOf(onWater),
      ...noonOn(onWater),
      ...THROAT,
      ...wellHead(TRAVEL, onWater(6, 80)),
    ],
  },
};

// the well's last stones over the Conduit's top, its foot behind the raft, the basin it floats in and the sluice beside it
export const NP_WELL_DRESS = {
  'np-well-lap': { file: 'ride/np-well-lap', anchor: 'left' },
  'np-well-foot': { file: 'ride/np-well-foot', anchor: 'left' },
  'np-well-basin': { file: 'ride/np-well-basin', anchor: 'left', sink: 48 },
  'np-well-sluice': { file: 'ride/np-well-sluice' },
};
