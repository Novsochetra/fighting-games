import { COURT_LAMPS, GATE_LAMP } from '../missions/specs/24-beng-mealea-lamps.js';
import { numbered } from './beng-mealea-frames.js';
import { lights } from './beng-mealea-light.js';
import { DOWN_THE_SHAFT, FIREFLIES } from './beng-mealea-sanctuary-fireflies.js';
import { burning, embers, litCourt, litStones, moths } from './beng-mealea-sanctuary-lamps.js';

// some of the painted stars twinkle: [x, y, how bright, ticks a twinkle]
const STARS = [
  [181, 8, 1, 190],
  [213, 28, 0.8, 260],
  [162, 40, 0.9, 230],
  [139, 59, 0.7, 310],
  [280, 39, 0.7, 210],
  [281, 63, 0.8, 240],
];

const twinkling = ([x, y, alpha, pulse], index) => ({
  name: `heap-star-${index % 2}`,
  ...{ x, y: y - 2, alpha, pulse, depth: 0.5 },
});

// bats go out over the hollow, across the open sky between the great tree and the gate
const BATS = {
  kind: 'seaTrails',
  plane: 'back',
  trails: [
    [30, 780, -140],
    [38, 780, -170],
    [74, 1130, -520],
  ].map(([y, every, start]) => ({
    frames: numbered('pass-bat-far', 6),
    ...{ period: 4, blend: 'source-over', from: 300, to: 90, y, speed: 1.1, every, start },
  })),
};

// the gate is a door, drawn over all that stands on the road, so its lamp and the candles somebody set at its
// foot are played over it. They burn from first to last and are none of the raiders'
const AT_GATE = () => 'gate';
const [[LAMP_AT, , LAMP_RISE]] = GATE_LAMP.stands;
const CANDLES = { x: 366, rise: 32, wick: 15 };
const BEFORE_GATE = {
  kind: 'loops',
  plane: 'behind',
  loops: [
    litStones([CANDLES.x, CANDLES.rise + CANDLES.wick], 'candles', { period: 8 }),
    { frames: numbered('dress/field-candles', 4), x: CANDLES.x, foot: 154, period: 6 },
    { frames: ['dress/heap-lamp-gate'], x: LAMP_AT, foot: 185 - LAMP_RISE },
  ].map((loop) => ({ ...loop, blend: 'source-over' })),
};

// they fall behind whoever fights here: a brown leaf before her pale cheek would be a wound on it
const LEAVES = {
  ...{ kind: 'leaves', plane: 'standing', color: 'dryLeaves' },
  ...{ count: 7, drift: 0.9, wind: -0.18 },
};

export const SANCTUARY_AIR = [
  lights('back', STARS.map(twinkling)),
  DOWN_THE_SHAFT,
  ...embers(COURT_LAMPS.flames),
  BEFORE_GATE,
  BATS,
  LEAVES,
];

// the raiders' five lamps; the fireflies are startled off as they go out: over the fight they would
// hide the ones that tell where she will kindle and which light is she
export const WHILE_LAMPS_BURN = [
  litCourt(COURT_LAMPS.flames),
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
  {
    kind: 'loops',
    plane: 'behind',
    loops: [
      litStones(GATE_LAMP.flames[0], 'gate', { lamp: 'gate' }),
      // over what that lamp lights
      ...BEFORE_GATE.loops,
    ],
  },
  ...burning(GATE_LAMP.flames, AT_GATE),
  FIREFLIES,
];
