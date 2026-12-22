import { gridOf } from '../missions/specs/21-phnom-da-grid.js';
import { LEDGES, LIP, PILES, ROWS } from './phnom-da-rice-fields.js';

const { at } = gridOf(4);

const four = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);
const swimming = (name) => four(`dress/${name}`);

const DRAGONFLY = { frames: four('dress/fields-dragonfly'), period: 3 };
const HOVERING = [
  { ...DRAGONFLY, x: 34, y: 142 },
  { ...DRAGONFLY, x: at(13), y: 158, phase: 7 },
  { ...DRAGONFLY, x: at(26), y: 108, phase: 4 },
];

// on the water before the dikes, nearer than the road: a row of its own under the flood's line
const NEARER = { parallax: 1.04, row: 204 };

const DUCKS = {
  ...NEARER,
  // before the low banks
  row: 213,
  frames: swimming('fields-duck'),
  period: 14,
  from: -196,
  to: 24,
  speed: 0.14,
  rest: 160,
  paces: true,
  sink: 2,
  bob: 1,
  wake: 18,
  followers: [{ frames: swimming('fields-ducklings'), behind: 36 }],
};
const PAIR = {
  ...NEARER,
  frames: swimming('drake'),
  period: 16,
  from: at(62),
  to: at(71),
  speed: 0.12,
  rest: 180,
  paces: true,
  sink: 2,
  bob: 1,
  wake: 16,
  followers: [{ frames: swimming('fields-duck'), behind: 27 }],
};
const DRAKE = {
  frames: swimming('drake'),
  period: 16,
  from: at(30),
  to: at(36),
  speed: 0.09,
  rest: 220,
  paces: true,
  sink: 2,
  bob: 1,
  wake: 16,
};
const SNAKE = {
  frames: [0, 1, 2].map((frame) => `dress/snake-${frame}`),
  period: 9,
  from: at(49),
  to: at(66),
  speed: 0.3,
  every: 1900,
  start: 300,
  sink: 1,
  wake: 10,
};
export const SWIMMERS = [DRAKE, SNAKE];

// belly-deep in the near water before the washed-out bank: she grazes and blows on the water, her tail
// goes against the flies, an ear flicks, she looks up; her calf stands behind her. They go up with the
// flood, as the canoe does, and leave clear the reed of the raider who waits under the water there
const beast = (name, order) => order.map((frame) => `dress/fields-${name}-${frame}`);
const BEASTS = [
  {
    frames: beast('calf', [0, 1, 3, 1, 0, 2, 2, 0, 3, 0]),
    x: at(51) + 4,
    foot: 7,
    onWater: true,
    period: 15,
    phase: 9,
  },
  {
    frames: beast('buffalo', [0, 1, 2, 3, 4, 1, 0, 5, 0, 5, 1, 2, 3, 4, 0, 6, 9, 6, 7, 8, 7, 6, 9]),
    x: at(49) + 1,
    foot: 11,
    onWater: true,
    period: 11,
  },
];
export const NEAR_SWIMMERS = [DUCKS, PAIR];

// what plays on its own spot before the road: the rice at the screen's foot, the buffalo, dragonflies
export const IN_FRONT = [PILES, LIP, ...ROWS, ...BEASTS, ...HOVERING];

export const SWALLOWS = {
  kind: 'swallows',
  plane: 'back',
  count: 2,
  row: 176,
  low: 14,
  high: 88,
  speed: 1.7,
  every: 900,
  frames: ['dress/swallow-0', 'dress/swallow-1'],
};

// every picture named here, which the road has to load for its air
export const LIFE_PICTURES = [
  ...LEDGES,
  ...IN_FRONT,
  ...SWIMMERS,
  ...NEAR_SWIMMERS,
  SWALLOWS,
].flatMap(({ frames, followers = [] }) => [
  ...frames,
  ...followers.flatMap((follower) => follower.frames),
]);
