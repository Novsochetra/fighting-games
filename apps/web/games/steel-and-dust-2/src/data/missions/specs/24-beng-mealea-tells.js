import { hideIn } from '../ambushes.js';

// a dove on whatever a raider crouches behind takes off a moment before he comes over it
export const DOVE_TELL = {
  sprite: 'dove-tell',
  period: 120,
  twitch: 8,
  glintRange: 120,
  burst: 'leaves',
  flush: 'dove-flight',
  flushTicks: 5,
  flushRise: 0.7,
  flees: true,
};

// width x height of what a raider can crouch behind, over the floor it stands on; `tuft` is how far the
// dove on it sits from its middle and its top
const COVERS = {
  planks: ['hide-planks', { width: 50, height: 39 }],
  // its pole slopes
  tarp: ['roofs-tarp', { width: 44, height: 40, tuft: [0, 5] }],
  stones: ['hide-stones', { width: 36, height: 40 }],
  jars: ['hide-jars', { width: 50, height: 39 }],
  // it lies under the broken cornice, so the dove sits at that one's free end
  fallenGable: ['hide-fallen-gable', { width: 48, height: 40, tuft: [35, -9] }],
  crib: ['hide-crib', { width: 40, height: 36 }],
  // a lamp burns over it, so the dove sits on the shelf beside that
  crates: ['hide-crates', { width: 46, height: 40, tuft: [23, -8] }],
};

export const cover = (at, name, where) => {
  const [piece, size] = COVERS[name];

  return [at, piece, where === undefined ? size : { ...size, where }];
};

export const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: DOVE_TELL });
