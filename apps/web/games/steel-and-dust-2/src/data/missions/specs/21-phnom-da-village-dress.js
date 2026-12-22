import { bridgeHeadOf } from './21-phnom-da-bridge.js';
import { gridOf } from './21-phnom-da-grid.js';
import { VILLAGE_STILTS } from './21-phnom-da-village-decks.js';

const { at } = gridOf(12);

// the bed of a gap lies this far under the road: what hangs or floats over it counts from there
const BED = 160;
const THICK = 16;

const LANDING = [
  [-86, 'spirit-pile', -86],
  [-86, 'spirit-house', 36],
  [-60, 'lotus-pot'],
  [-34, 'mortar'],
  [16, 'hen-in-coop'],
  [16, 'rooster-bobbing', 33],
  [44, 'lamp-post'],
  [74, 'stove'],
];

const MARKET = [
  [190, 'goods'],
  [152, 'puddle-24'],
  [294, 'puddle-24'],
  [166, 'spilt-baskets'],
  [350, 'cat-watch', BED + 40],
  [at(18) - 2, 'rail-32', 'behind'],
  [152, 'gourd', 'hang'],
  [174, 'chillies', 'hang'],
  [222, 'fish-trap-hung', 'hang'],
  [250, 'lantern-hung', 'hang'],
  [236, 'dove-left', 31],
  [at(18) + 2, 'net-coil', 'hang'],
  [250, 'lit-beam', -THICK],
];

const LONG_HOUSE = [
  [at(23) + 80, 'long-wall'],
  [436, 'lamp-wall-r-lit', 8],
  [460, 'low-table'],
  [514, 'cast-net', 6],
  [500, 'puddle-36'],
  [424, 'dove-left', 'top'],
  [439, 'dove-right', 'top'],
  [383, 'gutter-deck', -THICK],
  [397, 'net-swag', 'hang'],
  [438, 'hung-paddle', 'hang'],
  [468, 'garland', 'hang'],
  [520, 'hung-pot', 'hang'],
  [at(36), 'shed-back', -80],
  [582, 'fish-rack'],
  [619, 'cask'],
  [574, 'lantern-lit', -53],
  [613, 'gangplank', -65],
];

// the lift net's post stands at the yard deck's end, its lantern over the piglet, its bag out over
// the water against the open rain; under it lies what the flood and the raiders left of the next deck
const YARD = [
  [665, 'straw-heap'],
  [670, 'piglet-cold'],
  [680, 'bee-eater', 62],
  [at(45) + 9, 'frog-perched'],
  [at(47) + 8, 'mooring', -44],
  [713, 'torn-ends', BED - 25],
  [713, 'lift-net', BED + 32],
];

const HEADMAN = [
  [962, 'headman'],
  [965, 'cat'],
  [1000, 'puddle-24'],
  [793, 'lantern-bracket', 8],
  [794, 'lamp-bowl', 'hang'],
  [876, 'washing'],
  [922, 'water-jar'],
  [912, 'gutter-eave', 30],
  [794, 'lit-beam', -THICK],
  [at(54), 'hammock', 'hang'],
  [at(58), 'brace-48', -66],
  [at(61), 'bananas', 'hang'],
  [1079, 'crane'],
  [1092, 'jar-hung', 31 + THICK],
  [1077, 'raid-sack-0'],
  [1090, 'tray'],
  [1122, 'lantern-rod'],
  [1161, 'rail-32', 'behind'],
];

export const VILLAGE_DRESS = [
  ...VILLAGE_STILTS,
  ...LANDING,
  ...MARKET,
  ...LONG_HOUSE,
  ...YARD,
  ...HEADMAN,
  ...bridgeHeadOf(1152),
];
