import { hideIn } from '../ambushes.js';

// under the ground three bats hang by their claws from the cover's edge, and burst away
const BAT_TELL = {
  sprite: 'bat-cluster',
  sink: 13,
  period: 130,
  twitch: 10,
  glintRange: 120,
  burst: 'leaves',
  flush: 'bat-burst',
  flushTicks: 4,
  flushRise: 1.1,
  flushAway: 1.5,
  flushCeiling: 56,
  flees: true,
};

// outdoors a myna sits on the cover, gone before the raider under it leaps
export const MYNA_TELL = {
  sprite: 'myna',
  period: 120,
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
  roofed: BAT_TELL,
};

// width x height over the ground of what a raider can crouch behind
export const COVERS = {
  boat: ['hide-boat', { width: 64, height: 36 }],
  bamboo: ['hide-bamboo', { width: 58, height: 40 }],
  oxCart: ['hide-ox-cart', { width: 56, height: 40 }],
  fishBaskets: ['hide-fish-baskets', { width: 46, height: 40 }],
  juiceCart: ['hide-juice-cart', { width: 50, height: 42 }],
  sackSledge: ['hide-sack-sledge', { width: 54, height: 40 }],
  crates: ['hide-crates', { width: 50, height: 40 }],
  stalagmites: ['hide-stalagmites', { width: 44, height: 44 }],
  tubSledge: ['hide-tub-sledge', { width: 54, height: 40 }],
  // in the Deep's own tones
  deepSacks: ['hide-deep-sacks', { width: 46, height: 40 }],
  deepTubs: ['hide-deep-tub-sledge', { width: 54, height: 40 }],
  deepCart: ['dp-mine-cart', { width: 54, height: 42 }],
  // low ones: over them the five towers' doorways are seen
  towerCornice: ['hide-tower-cornice', { width: 48, height: 22 }],
  towerLaterite: ['hide-tower-laterite', { width: 46, height: 22 }],
};

export const cover = (at, name) => [at, ...COVERS[name]];

export const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: MYNA_TELL });
