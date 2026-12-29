// the guano miners' hoist, up the chimney from the Deep to the paving of the five towers, and the
// bats that leave with it; its pictures are drawn by concepts/stages/phnom-banan/scripts/pb_rides.py

// the wall's column under the deck's middle stands 332 in, and 64 into the screen as the ride ends
const WALL_X = -268;
const WALL_ROWS = 1104;
const along = { drifts: 1 };
const LOOKS = 64;
// the shares of the ride in which the lantern swings in the wind of the bats
const LEANS = [0.46, 0.93];

// a small picture on the wall, by the wall's own column and the row it stands on
const onWall = (name, { x, foot, frames = 0, period = 8, ...more }) => ({
  name: `ride/${name}${frames ? '-0' : ''}`,
  ...(frames && {
    frames: Array.from({ length: frames }, (_, i) => `ride/${name}-${i}`),
    period,
  }),
  x: WALL_X + x,
  from: WALL_ROWS - foot,
  ...along,
  ...more,
});

const torch = (x, foot, period) =>
  onWall('pb-torch', { x, foot, frames: 6, period, lights: [[10, 10]] });

const lookAt = (share) => (share >= LEANS[0] && share < LEANS[1] ? 4 : 0);

export const PB_HOIST = {
  carrier: {
    name: 'ride/pb-hoist-0',
    top: 87,
    ropes: [26, 101],
    rope: 'ride/pb-hoist-rope',
    ropeTop: 58,
    // the paving's edge, before it as long as it hangs in its well
    lip: 'ride/pb-well-lip',
    // the Gravity Warden's coming shakes it loose, and it falls back down its well
    drops: { after: 34, creaks: 26, rows: 300, dust: 'smoke-cloud' },
    dust: true,
    sway: { amount: 2, period: 170 },
    glow: [14, 34],
    frames: Array.from({ length: LOOKS }, (_, i) => ({
      at: 0.001 + i / LOOKS,
      name: `ride/pb-hoist-${(i % 4) + lookAt(i / LOOKS)}`,
    })),
  },
  cue: 'light',
  lotus: false,
  carryFronts: 'clear',
  // the raiders wait on the landing's floor
  lurk: { row: 656, spots: [-20, 148], from: 0.05, rise: 0.051 },
  opening: { shaft: 'ride/pb-well-back' },
  skyAhead: 0.12,
  // the summit's own courses end at the foot of its screen, where the painted well goes on
  kitCourses: 4,
  // the bats: they come `lasts` ticks before the ride is over, and none comes for its `last` ones
  show: {
    kind: 'batRise',
    lasts: 560,
    last: 104,
    weight: { name: 'ride-weight', rope: 'ride-rope', at: 0.505, level: 60, x: 66, wheel: 240 },
    dark: { name: 'ride-dark', lamp: [-48, -53], ticks: [10, 100, 255, 335], most: 0.72 },
    great: [
      { at: 84, x: 170, way: 1 },
      { at: 176, x: 330, way: -1 },
      { at: 262, x: 150, way: 1 },
      { at: 338, x: 344, way: -1 },
      { at: 410, x: 160, way: 1 },
    ],
    outpour: { name: 'back', at: 258, lasts: 170, over: 142 },
  },
  shaft: {
    height: 1040,
    seams: false,
    layers: [
      { name: 'ride/pb-hoist-wall', x: WALL_X, ...along },
      // the Deep's roof ends ragged on the wall, before it, so no ruled line parts them
      { name: 'ride/dp-join-hoist', x: WALL_X - 108, ...along, join: true },
      onWall('pb-well-face', { x: 232, foot: 160 }),
      onWall('pb-hoist-roost', { x: 0, foot: WALL_ROWS, frames: 4, period: 34 }),
      onWall('pb-trickle', { x: 410, foot: 1044, frames: 4, period: 6 }),
      torch(212, 1004, 6),
      torch(448, 890, 7),
      onWall('pb-candles', { x: 486, foot: 602, frames: 4, period: 9, lights: [[14, 4]] }),
      // the landing's edge, and the bowl that burns on it, pass before the hoist as it rises behind them
      onWall('pb-well-lip', { x: 232, foot: 64, front: true }),
      onWall('pb-well-bowl', { x: 350, foot: 0, frames: 8, period: 4, front: true }),
    ],
  },
};

// the way up over the Deep with the posts down to the hoist's floor, and the frame over the paving
export const PB_HOIST_DRESS = {
  'pb-hoist-foot': { file: 'ride/pb-hoist-foot', behind: true },
  'pb-hoist-posts': { file: 'ride/pb-hoist-posts', behind: true },
  'pb-well-crane': { file: 'ride/pb-well-crane', behind: true },
};

// the pictures its show plays, among the road's own effects
export const PB_RIDE_FX = [
  'ride-bats',
  'ride-bats-far',
  'ride-bat-great',
  'ride-dark',
  'ride-weight',
  'ride-rope',
];
