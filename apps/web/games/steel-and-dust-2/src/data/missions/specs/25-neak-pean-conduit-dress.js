// [offset, piece, where] each, as placeDress in tile-layout.js reads them; the screens one after the
// other, what stands behind first
const LANDING = [
  [-48, 'cz-stone'],
  [102, 'cz-heap'],
  [66, 'pl-fern-wide'],
  [147, 'pl-moss'],
];

// the raiders' camp in the first vault: a shelf for what they dug up, and a lamp they found there
const VAULT = [
  [140, 'cz-pillar'],
  [300, 'cz-pillar'],
  [241, 'cz-lamp', 'top'],
];

const SUMP = [
  // out of the hoist's broken earth, from its dark underside
  [352, 'cz-roots-64', 'hang', 3],
  [402, 'cz-block-b'],
  [465, 'cz-frog'],
];

// the vault's carved lintel has cracked through, and the diggers have shored what hangs under it
const SQUEEZE = [[512, 'cz-timbers', 1]];

const HALL = [
  [660, 'cz-rootwall'],
  [677, 'pl-lotus-flat', -1],
  // a turtle on the low stone where the basin brims over
  [768, 'cz-block-a'],
  [768, 'cz-turtle', 8],
];

// the raiders have a drowned temple bell in their sling, under their boardwalk
const CISTERN = [
  [966, 'cz-pillar'],
  [864, 'cz-bell', 1],
  [898, 'cz-block-b'],
  [930, 'cz-roots-40', 'hang'],
];

// on the wall of the old well, so after the well itself
export const CONDUIT_WELL_DRESS = [[1018, 'pl-fern-wide']];

export const CONDUIT_DRESS = [...LANDING, ...VAULT, ...SUMP, ...SQUEEZE, ...HALL, ...CISTERN];
