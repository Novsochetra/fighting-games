import { hideIn } from '../ambushes.js';

const MYNA_TELL = {
  sprite: 'myna',
  period: 110,
  twitch: 8,
  glintRange: 120,
  burst: 'leaves',
  flush: 'myna-flight',
  flushTicks: 4,
  flushRise: 0.8,
  flushAway: 1.5,
  // under the status bars, so it leaves by the side
  flushCeiling: 56,
  flees: true,
};

const GECKO_TELL = {
  sprite: 'gecko',
  period: 130,
  twitch: 10,
  glintRange: 120,
  burst: 'grit',
  flush: 'gecko-leap',
  flushTicks: 12,
  flushAway: 1.1,
  flushRise: -1,
  flushHop: 18,
  flees: true,
};

// width x height over the ground of what a raider can crouch behind
export const COVERS = {
  boat: ['hide-boat', { width: 64, height: 36 }],
  cart: ['hide-cart', { width: 64, height: 40 }],
  sledge: ['hide-sledge', { width: 50, height: 40 }],
  duskCrates: ['hide-crates-dusk', { width: 46, height: 40 }],
  heap: ['hide-heap', { width: 58, height: 44 }],
  roots: ['hide-roots', { width: 54, height: 40 }],
  lintel: ['hide-lintel', { width: 56, height: 38 }],
};

export const cover = (at, name) => [at, ...COVERS[name]];

export const hideByDay = (kinds, at) => hideIn(kinds, { cover: at, tell: MYNA_TELL });
export const hideInDusk = (kinds, at) => hideIn(kinds, { cover: at, tell: GECKO_TELL });
