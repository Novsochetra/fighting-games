import { gridOf } from './21-phnom-da-grid.js';

const { at } = gridOf(8);

// the pictures the terraces stand on, each from its left end: its foot is this deep under the road,
// so it is raised by that much less than the ground there
const FOOT = -56;
const under = (block, rise, name) => [at(block), name, FOOT - rise];

const MASONRY = [
  [0, 'vault-landing', FOOT - 32],
  under(9, 32, 'vault-first'),
  under(35, 48, 'vault-court'),
  under(45, 48, 'vault-stair'),
  under(51, 80, 'vault-upper'),
  // the floor of the vault that has fallen in under the terrace's end
  under(60, 16, 'vault-low'),
  under(67, 96, 'vault-last'),
  [at(26) - 8, 'terrace-tunnel', -24 - 80],
  // its plinth goes down into the settled floor before it
  [at(35) + 4, 'terrace-shrine-wall', -8],
];

// up from the hoist: the wet stair, the breach the old tree's roots hang in, and the gallery with the raiders' lookout on its roof
const FIRST_TERRACE = [
  [80, 'terrace-hoist-head'],
  [306, 'terrace-hung-bowl', -60],
  [197, 'terrace-puddle-0'],
  [231, 'terrace-grass-1'],
  // rooted in the kerb and down to the water
  [186, 'terrace-old-tree', -66],
  [292, 'terrace-creeper-short', -17],
  [412, 'terrace-tree', 'behind'],
  [at(18), 'terrace-gallery'],
  [364, 'terrace-gable'],
  // over the paving it has lifted, and down both its faces
  [368, 'terrace-knoll-roots', -60],
  [293, 'terrace-finial'],
  [414, 'terrace-petals'],
  [526, 'terrace-wagtail', 78],
];

// where the terrace has come down: its drain, open to the day
const COLLAPSE = [
  [at(25) + 4, 'terrace-tunnel-brow', -80],
  [418, 'terrace-root-3', -72],
  [433, 'terrace-sprig'],
  [474, 'terrace-puddle-1'],
  [494, 'terrace-wreck', -28],
  [521, 'terrace-fern-0'],
  [474, 'frog-shy'],
  [458, 'terrace-lamp'],
];

const SUNK_COURT = [
  [612, 'terrace-rope'],
  [570, 'terrace-fern-1'],
  [626, 'terrace-lamp', 8],
  [686, 'terrace-lamp', 8],
  [588, 'terrace-creeper-curtain', -25],
  [727, 'terrace-creeper-pair', -34],
];

const KNOLL = [
  [816, 'terrace-frame'],
  [793, 'terrace-gecko', 26],
  [797, 'terrace-grass-0'],
];

const CAMP = [
  [at(52), 'terrace-camp-wall'],
  [874, 'terrace-hearth'],
  [897, 'raid-pot'],
  [960, 'terrace-gate-camp'],
  [852, 'terrace-creeper-curtain', -25],
  [1004, 'terrace-creeper-long', 14],
  [1098, 'stage-wall-foot', 'behind'],
  [1044, 'terrace-pail', 'top'],
  [1064, 'raid-sack-0', 'top'],
];

export const TERRACES_DRESS = [
  ...MASONRY,
  ...FIRST_TERRACE,
  ...COLLAPSE,
  ...SUNK_COURT,
  ...KNOLL,
  ...CAMP,
];
