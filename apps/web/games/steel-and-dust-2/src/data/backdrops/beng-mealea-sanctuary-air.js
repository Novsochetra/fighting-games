import { COURT_LAMPS, GATE_LAMP } from '../missions/specs/24-beng-mealea-lamps.js';
import { numbered } from './beng-mealea-frames.js';
import { lights } from './beng-mealea-light.js';
import { DOWN_THE_SHAFT, FIREFLIES } from './beng-mealea-sanctuary-fireflies.js';
import {
  burning,
  embers,
  litFrames,
  litHoist,
  litStones,
  moths,
} from './beng-mealea-sanctuary-lamps.js';
import { DRIPPING, FLOODED, IN_THE_ADIT } from './beng-mealea-sanctuary-under.js';

// [x, y, how bright, ticks a twinkle], where the trees leave the sky open however far their crowns lean,
// and none within the moon's round
const STARS = [
  [199, 51, 1, 190],
  [191, 63, 0.8, 260],
  [205, 81, 0.9, 230],
  [166, 64, 0.7, 310],
  [251, 72, 0.7, 210],
  [176, 54, 0.8, 240],
  [222, 77, 0.6, 330],
];

const twinkling = ([x, y, alpha, pulse], index) => ({
  name: `heap-star-${index % 2}`,
  x,
  y: y - 2,
  alpha,
  pulse,
  depth: 0.5,
});

const SKY = lights('back', [
  { name: 'heap-moonlight', x: 236, y: -4, alpha: 0.7, pulse: 700, depth: 0.15 },
  // and what of its light comes down through the mist, onto the altar
  { name: 'heap-moonbeam', x: 218, y: 56, alpha: 0.6, pulse: 940, depth: 0.25 },
  ...STARS.map(twinkling),
]);

// bats go out over the hollow in one loose flock, across the open sky between the two great crowns
const FLOCK = {
  kind: 'seaTrails',
  color: 'bird',
  plane: 'back',
  trails: [
    {
      frames: numbered('heap-flock', 6),
      ...{ period: 5, blend: 'source-over', from: 312, to: 158, y: 30 },
      ...{ speed: 0.62, every: 780, start: -140 },
    },
  ],
};

// straw and moss rooted in the edge of the floor under the thorns, and hanging over it: [x, which]. They are
// laid on after those, or the canes would hide them
const TUFTS = [
  [124, 0],
  [143, 2],
  [235, 1],
  [254, 3],
].map(([x, which]) => ({ frames: [`dress/heap-tuft-${which}`], x, foot: 189 }));

// candles somebody set at the last gate's foot. They burn from first to last and are none of her lamps
const CANDLES_AT = 330;
const CANDLES = [
  {
    kind: 'loops',
    plane: 'behind',
    loops: [
      ...TUFTS,
      // the step, its lip and the foot of the gate as they light them
      { frames: litFrames('candles'), x: CANDLES_AT, y: 121, period: 8 },
      { frames: numbered('heap-candles', 4), x: CANDLES_AT, foot: 153, period: 9 },
    ].map((loop) => ({ ...loop, blend: 'source-over' })),
  },
  lights('behind', [
    { name: 'heap-ember-halo', x: CANDLES_AT, y: 134, alpha: 0.6, pulse: 260, depth: 0.2 },
  ]),
];

// they fall behind whoever fights here: a brown leaf before her pale cheek would be a wound on it
const LEAVES = {
  ...{ kind: 'leaves', plane: 'standing', color: 'dryLeaves' },
  ...{ count: 7, drift: 0.9, wind: -0.18 },
};

const AT_GATE = () => 'gate';

export const SANCTUARY_AIR = [
  SKY,
  IN_THE_ADIT,
  DOWN_THE_SHAFT,
  ...embers(COURT_LAMPS.flames),
  ...CANDLES,
  FLOODED,
  FLOCK,
  LEAVES,
  DRIPPING,
];

// the raiders' five lamps; the fireflies are startled off as they go out: over the fight they would
// hide the ones that tell where she will kindle and which light is she
export const WHILE_LAMPS_BURN = [
  litStones(COURT_LAMPS.flames),
  litHoist(COURT_LAMPS.flames),
  ...burning(COURT_LAMPS.flames),
  moths(COURT_LAMPS.flames),
  FIREFLIES,
];

const breathing = (pulse, reach) => ({ pulse, depth: 0.25, sway: { reach, period: pulse * 2 } });

// half beaten she brings the mist up out of the stones
export const HER_MIST = [
  lights('road', [
    { name: 'heap-rising-0', x: 182, y: 150, alpha: 0.7, ...breathing(620, 9) },
    { name: 'heap-rising-1', x: 199, y: 151, alpha: 0.7, ...breathing(810, -11) },
  ]),
];

// she has gone home: her light stands in the gate's lamp, and the fireflies are back
export const ONCE_SHE_IS_HOME = [
  litStones(GATE_LAMP.flames, AT_GATE),
  // over what that lamp lights
  CANDLES[0],
  ...burning(GATE_LAMP.flames, AT_GATE),
  FIREFLIES,
];
