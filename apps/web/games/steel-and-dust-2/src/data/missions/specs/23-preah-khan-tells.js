import { hideIn } from '../ambushes.js';

// what he carries bobs behind the cover, its tip over the cover's own edge, and the myna that sat there
// is off over the road as he gathers himself, once the zone's name is off the screen he leaps across
const peeking = (sprite) => ({
  sprite,
  peeks: true,
  period: 120,
  twitch: 10,
  glintRange: 120,
  burst: 'grit',
  flush: 'myna-flight',
  fliesOff: true,
  flees: true,
  afterName: true,
});

// by who hides there: another raider needs a sign of his own, cut out of his own sheet
const TELLS = { runner: peeking('tell-machete') };

export const tellOf = (kind) => TELLS[kind];

// the sun behind the hide throws his shadow on its skin
export const HIDE_SHADOW_TELL = {
  sprite: 'tell-shadow',
  period: 120,
  twitch: 10,
  // his eyes are behind the skin
  glintRange: 0,
  burst: 'grit',
};

// width x height over the ground: what a raider crouches behind and where a blow lands; `tuft` moves
// his sign off the middle of that top, onto the edge of the picture there, his fist behind it
export const COVERS = {
  // hides nobody, so the player is never sure
  mound: ['hide-mound', { width: 48, height: 62 }],
  // its hay is piled higher than where a blow lands, and it is open under the hay
  oxcart: ['hide-oxcart', { width: 58, height: 52, tuft: [9, -30], stir: true, crest: 80 }],
  crates: ['hide-crates', { width: 48, height: 52, tuft: [-3, 1], stir: true }],
  sledge: ['hide-sledge', { width: 71, height: 58, tuft: [-12, 0], stir: true }],
  windbreak: ['hide-windbreak', { width: 58, height: 50, tuft: [0, 48], stir: true }],
  // over the rim of the left one, not between the two
  jars: ['hide-jars', { width: 56, height: 38, tuft: [-16, -5], stir: true }],
  pediment: ['hide-pediment', { width: 56, height: 46, tuft: [-9, 6], stir: true }],
};

export const cover = (at, name) => [at, ...COVERS[name]];

export const hide = (kinds, at, tell = tellOf(kinds[0])) => hideIn(kinds, { cover: at, tell });
