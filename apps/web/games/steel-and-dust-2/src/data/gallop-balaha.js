// Balaha's scenes, step by step: the pose (render/scene/gallop/horse-poses.js), the ticks it is held
// and the way he faces

const step = (pose, ticks, facing, extra = {}) => ({ pose, ticks, facing, ...extra });

// round about by the front: his chest to us, his mane flung after him, then his forelegs come down
const turn = (facing) => [
  step('front', 4, -facing),
  step('front', 4, facing),
  step('round', 6, facing),
];

// he comes in facing left, rears, lands with all his weight and turns to the way he will draw
export const ARRIVAL = [
  step('crouch', 6, -1),
  step('rise', 5, -1),
  step('half', 5, -1),
  step('top', 6, -1),
  step('blown', 5, -1),
  step('top', 5, -1),
  step('blown', 5, -1),
  step('down', 6, -1),
  step('crouch', 8, -1, { lands: true }),
  step('stand', 5, -1),
  ...turn(1),
  step('stand', 6, 1),
];

// where he waits for them ashore he stands a moment, and turns to the way they come from
export const FACE = [step('stand', 10, 1), ...turn(-1)];

// he bows to the hero who comes up to him
export const BOW = [
  step('stand', 10, -1),
  step('lower', 8, -1),
  step('fold', 8, -1),
  step('bow', 96, -1, { breathes: 'bowOut' }),
];

export const RISE = [step('fold', 8, -1), step('lower', 8, -1), step('stand', 14, -1)];

// run past, he only gathers himself to go
export const GATHER = [step('crouch', 8, -1)];

export const BREATH = 24;

// how he goes up over the bank, in frames of his gallop (`gait`) and poses: he gathers on the water,
// springs off his hind legs, draws all four up over the edge, reaches down and takes his weight on his
// fore legs. `air` is where he is off the ground, `on` px a tick he makes
export const LEAP_ASHORE = [
  { gait: 5, ticks: 3, on: 2 },
  { gait: 6, ticks: 4, on: 2.2 },
  { pose: 'spring', ticks: 6, on: 2.4 },
  { pose: 'over', ticks: 9, on: 2.7, air: true },
  { pose: 'reach', ticks: 9, on: 2.7, air: true },
  { pose: 'land', ticks: 7, on: 1.9, lands: true },
];

export const LEAP_HEIGHT = 16;
