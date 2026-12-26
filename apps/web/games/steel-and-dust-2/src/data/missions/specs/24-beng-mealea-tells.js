import { hideIn } from '../ambushes.js';

// a dove on whatever a raider crouches behind takes off a moment before he comes over it; its tail hangs down
// over the edge (`sink`)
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
  sink: 7,
};

// width x height of what a raider can crouch behind, over the floor it stands on; `tuft` is how far the
// dove on it sits from its middle and its top
const COVERS = {
  tarp: ['roofs-tarp', { width: 44, height: 40 }],
  sledge: ['roofs-sledge', { width: 40, height: 40 }],
  potters: ['roofs-jars', { width: 44, height: 40 }],
  // it lies under the broken cornice, so the dove sits at that one's free end
  fallenGable: ['pass-hide-roof', { width: 48, height: 40, tuft: [20, 6] }],
  crib: ['pass-hide-logs', { width: 44, height: 36 }],
  // a lamp burns over it, so the dove sits on the shelf beside that
  crates: ['pass-hide-jars', { width: 46, height: 37, tuft: [15, 2] }],
};

export const cover = (at, name, where) => {
  const [piece, size] = COVERS[name];

  return [at, piece, where === undefined ? size : { ...size, where }];
};

export const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: DOVE_TELL });
