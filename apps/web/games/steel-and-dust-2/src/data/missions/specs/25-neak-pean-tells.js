import { hideIn } from '../ambushes.js';

// under a roof, or where a bird is one thing too many, a frog sits there instead, and jumps off into the water
export const FROG_TELL = {
  sprite: 'frog',
  period: 140,
  twitch: 10,
  glintRange: 120,
  burst: 'leaves',
  flush: 'frog-leap',
  flushTicks: 14,
  flushAway: 1.2,
  // over the lip of the jar and down behind it into the water
  flushRise: -1.3,
  flushHop: 22,
  flees: true,
};

// a white egret on the cover, gone before the raider under it leaps
const EGRET_TELL = {
  sprite: 'egret',
  period: 120,
  twitch: 8,
  glintRange: 120,
  burst: 'leaves',
  flush: 'egret-flight',
  flushTicks: 4,
  flushRise: 0.7,
  flushAway: 1.4,
  // under the status bars, so it leaves by the side
  flushCeiling: 56,
  flees: true,
  roofed: FROG_TELL,
};

// width x height over the ground of what a raider can crouch behind
export const COVERS = {
  dugout: ['ed-hide-canoe', { width: 64, height: 36 }],
  jars: ['ed-hide-jars', { width: 46, height: 38 }],
  stores: ['ed-hide-stores', { width: 46, height: 40 }],
  kerbJars: ['cz-cover', { width: 54, height: 42 }],
  poolSilt: ['pool-silt-cover', { width: 62, height: 36 }],
  poolLow: ['pool-silt-low', { width: 42, height: 37, tuft: [-2, 0] }],
};

export const cover = (at, name) => [at, ...COVERS[name]];

export const hide = (kinds, at, tell = EGRET_TELL) => hideIn(kinds, { cover: at, tell });
