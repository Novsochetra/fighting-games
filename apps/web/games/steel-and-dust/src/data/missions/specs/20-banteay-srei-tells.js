import { hideIn } from '../ambushes.js';

export const DUST_TELL = {
  sprite: 'tell-dust',
  twitch: 10,
  period: 120,
  glintRange: 120,
  burst: 'grit',
  flush: 'tell-burst',
  flushTicks: 8,
  drops: true,
};

// width x height over the ground, each picture sunk 3 rows into it on its shadow
export const COVERS = {
  straw: ['hide-straw', { width: 32, height: 51 }],
  cart: ['hide-cart', { width: 42, height: 40 }],
  boat: ['hide-boat', { width: 64, height: 40 }],
  guardian: ['hide-guardian', { width: 48, height: 40 }],
  pediment: ['hide-pediment', { width: 40, height: 40 }],
  blocks: ['hide-blocks', { width: 41, height: 44 }],
  siege: ['hide-siege-cart', { width: 64, height: 44, tuft: [-6, 6] }],
  crates: ['hide-crates', { width: 51, height: 38 }],
  crateStack: ['hide-crates-terrace', { width: 45, height: 44 }],
  urn: ['hide-urn', { width: 37, height: 38 }],
  courtPediment: ['hide-pediment-court', { width: 40, height: 40 }],
};

export const cover = (at, name) => [at, ...COVERS[name]];

export const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: DUST_TELL });
