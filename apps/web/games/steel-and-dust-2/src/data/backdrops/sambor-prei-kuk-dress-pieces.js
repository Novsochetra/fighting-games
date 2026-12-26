const each = (prefix, names) => names.split(' ').map((name) => `${prefix}-${name}`);

// what a raider hides behind, on a shadow and with a little of its zone's grass over its foot
export const COVER_PIECES = [
  ...each('hide', 'cart mound bricks doorframe canoe laterite sorting boulders sledge'),
  ...each('hide', 'rootmass pinnacle spoil baskets lintels barrel'),
];

// small things on the ground, each on its own shadow: a zone's own, then the raiders', the offerings
// and the fallen carvings
export const SMALL_PIECES = [
  ...each('fo', 'grass grass-tall grass-low cycad leaves-low stone stone-low fern bamboo chips'),
  ...each('mo', 'reeds grass pot pot-wide rope-post laterite lotus palace-gate gate-door'),
  ...each('ra', 'grass branch bricks'),
  ...each('fi', 'leaves fern bricks lotus-brick figs seedling finial tools sapling-heap pier'),
  ...each('fi', 'heave-a heave-b stump baskets pediment gourds fig-heap fig-few tower-stump'),
  ...each('di', 'hoes soil bricks lintels table baskets'),
  ...each('dig', 'heap shore shore-b pier pyramid pediment'),
  ...each('te', 'bricks rubble lion-plinth hoist-head'),
  ...each('rd', 'tripod tools wood roll gourds sacks stakes stakes-short'),
  ...['of-candles', 'of-incense', 'cv-beads'],
];

// landmarks and big works that stand whole behind the fight
export const GREAT_PIECES = [
  ...each('tree', 'nests tall-a tall-b tall-c'),
  ...['root-arch-b', 'north-gate', 'palms', 'wheel-spoked', 'rope-drum', 'sledge-load'],
  'stone-frame',
];

// no shadow: set into a face, falling over a lip or standing in the moat
export const FLAT_PIECES = [
  ...each('wall', 'crack-a crack-b crack-d root-a root-b root-c root-d moss-a moss-b'),
  ...each('wall', 'fern-a fern-b fern-c niche-fig niche-ravine drain'),
  ...each(
    'fi',
    'cellar step recess slit niche-broken facing ledge-prop root-niche shelf blind-arch',
  ),
  ...each('dig', 'drain crack crack-low spill-down spill-up course lintel core lamp-foot'),
  ...each('dig', 'drain-b niche ledge'),
  'fo-puddle',
  ...each('fo', 'mass-a mass-b mass-c mass-d mass-e lip-r-a lip-r-b lip-l-a lip-l-b hump-a hump-b'),
  ...each('fo', 'hump-c pillar-a pillar-b teeth-a teeth-b comb mass-f mass-g bank snag'),
  ...each('fall', '24 32 48 dry-24 dry-32 dry-48 fig-24 fig-32 fig-48'),
  ...each('mo', 'causeway culvert quay last-pier drain grip-nests'),
];

// what stands in the old moat as the rafts go by, its foot under the water's front, and its
// reflection (`-wet`)
export const PASSING_PIECES = [
  ...each('pass', 'stump-low stump-mid stump-tall pinnacle post snag lotus lotus-seed lotus-young'),
  ...each('pass', 'stump-low-wet stump-mid-wet stump-tall-wet pinnacle-wet post-wet snag-wet'),
  ...each('pass', 'lotus-wet lotus-seed-wet lotus-young-wet'),
  // the ferry's rope, in front of them, the face of the bank it ends at and a block off it
  ...each('pass', 'rope bank block'),
];

// the Dig's timber props standing and knocked out, the block of footing each holds up, and a loose one
export const PROP_PIECES = [
  ...each('dig', 'prop-log prop-block prop-log-fallen lump lump-seam lump-scar'),
  // the `look` b of the same prop, for a second one near it
  ...each('dig', 'prop-log-b prop-block-b prop-log-fallen-b'),
];

// hung from an underside or from the sky, swaying: of its kind, the longest that clears the floor
export const HANGING_ROOTS = [
  ...each('hang', 'root root-24 root-32 root-48 root-72'),
  ...each('hang', 'fig fig-32 fig-48 fig-72 fig-104'),
];
export const HANGING_PIECES = each('hang', 'creep creep-24 creep-32 creep-48');

// how many rows of each root hang under the rim it grips
export const GRIPPING = {
  'fi-grip-a': 56,
  'fi-grip-b': 56,
  'fi-ledge-grip': 41,
  'fi-nest-fork': 2,
};
