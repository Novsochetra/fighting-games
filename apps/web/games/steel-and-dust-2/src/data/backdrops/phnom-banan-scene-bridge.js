import { BRIDGE_PLATE, dayLayers, glintsFrom, hillAt, shimmer } from './phnom-banan-scene-day.js';

const LEFT = 1752;
const standing = dayLayers('br', 534);

// where the camera stands as the hill comes a step nearer: each step is one picture a little larger
// with its middle tower on the same column. It comes in whole over the last, which goes after it, so
// the hill never leaves the river, and quickly, as two sizes at once look like a blur
const STEPS = [-522, -362, -211, -57, 79, 214, 333, 451, 555, 656, 747, 835, 913];
const SWAP = 1;
// from this step on its foot lies nearer than the far shore
const BEFORE_SHORE = 4;

const goneAt = (camera) => ({ fadeOut: [camera + SWAP, camera + SWAP + 1] });

const nearer = STEPS.map((camera, step) =>
  // the first is the Riverbank's own, the rest stand in this hour's light
  hillAt(step ? `br-${step}` : 0, LEFT, {
    ...shimmer(112 + Math.round(step * 3.2), 120),
    fadeIn: [camera, camera + (step ? SWAP : 1)],
    ...(step < STEPS.length - 1 ? goneAt(STEPS[step + 1]) : { fade: true }),
    ...(step >= BEFORE_SHORE && { order: 0.1 }),
  }),
);

// each plane is there within a few steps, after the Riverbank's own has gone, and goes with the sky
const stays = (camera) => ({ fade: false, fadeIn: [camera, camera + 40], fadeOut: [740, 900] });

export const BRIDGE_SCENE = {
  plate: { ...BRIDGE_PLATE, name: 'br-plate' },
  grade: { multiply: ['afternoon', 0.06], sun: ['paleGold', 0.06, 'left'] },
  layers: [
    glintsFrom(534),
    ...nearer,
    standing('far', 0.08, { ...shimmer(120, 120), ...stays(-476) }),
    standing('mid', 0.3, { ...shimmer(153, 100), ...stays(-492) }),
  ],
  fronts: [standing('front', 1.25)],
  ambient: [],
};
