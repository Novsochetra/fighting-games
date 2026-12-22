import { gridOf } from './21-phnom-da-grid.js';

const { at } = gridOf(4);

// a gap's bed is this far under the road
const BED = 160;
const overGap = (rise) => rise + BED;

const LANDING = [
  [-176, 'fields-palm', 'behind'],
  // the path is walked level: the door's stone apron, boards on piles where the water took the bund,
  // and what is left of the bund, a turfed lip of clay over the flood, are only its picture
  [-247, 'fields-apron', -17],
  [-174, 'fields-palm-foot', -18],
  [-117, 'fields-rail', 'behind', -15],
  [-117, 'fields-causeway', -15],
  [-40, 'fields-bund', -14],
  [-60, 'fields-tussock-a', -11],
  [2, 'fields-tussock-c', -12],
  [26, 'fields-bank-mid', -21],
];

const FIRST_DIKE = [
  [at(3) + 4, 'fields-rows-short', -1],
  [at(2) + 10, 'frog-shy'],
  [at(4) + 8, 'rice-a'],
  [at(5) + 12, 'rice-b'],
  [at(4) + 6, 'fields-post-shelf', -34],
  [at(7) + 4, 'fields-bank-short', -61],
  [at(8), 'terrace-creeper-1', -19],
  [at(8) + 10, 'fields-hoe'],
  [at(10) + 1, 'drain', -57],
  [at(10), 'fields-post-stage', -64],
  [at(9) + 10, 'snails', -40],
  [at(12) + 8, 'fields-crate'],
  [at(11) + 6, 'fields-embers'],
  [at(12), 'fields-roof', 'top'],
  [at(14) + 1, 'fields-vine-1', -36],
  [at(10) + 9, 'fields-gourd', 'top'],
  [at(13) + 9, 'fields-bank-short', -61],
  [at(15) + 10, 'grass'],
  [at(16) + 9, 'fields-roots-a', -50],
  [at(17), 'fields-post-rooted', -82],
  [at(17) - 8, 'fields-sheaf'],
  [at(19) + 2, 'straw-heap'],
];

const BREACH = [
  [at(20) + 9, 'fields-stump', overGap(-32)],
  [at(23) + 13, 'fields-palm-lean', overGap(36)],
  [at(23) + 1, 'fields-rack', overGap(20)],
  [at(25) + 9, 'fields-trap-lean'],
  [at(25) + 6, 'fields-stakes', -64],
  [at(27) + 8, 'fields-bank-mid', -61],
  [at(28), 'fields-post-ledge', -66],
  [at(26) + 9, 'terrace-creeper-2', -27],
];

// the sluice: its arch, the gate over the road, and under the road its recess with the gate's foot
// and the keeper's lamp over the steps, the steps and jambs before it, its ends let into the clay
const SLUICE = [
  [at(31) + 6, 'fields-krama', 'behind', -3],
  [at(29) + 9, 'fields-lip', -16],
  // two lumps that still hang from the dike's underside, and roots between them down to the water
  [at(33) + 7, 'fields-hang', -74],
  [at(31) + 3, 'fields-curtain-a', -46],
  [at(35) + 1, 'fields-vine-0', -28],
  [at(37) + 2, 'terrace-creeper-0', -13],
  [at(38) - 2, 'fields-arch', -56],
  [at(42), 'fields-gate', 'behind', 64],
  [at(43), 'fields-recess', 'behind', -24],
  [at(46) + 3, 'fields-jamb-r'],
  [at(43), 'fields-lintel', 'top', -18],
  [at(39) + 13, 'fields-jamb-l', -48],
  [at(43), 'fields-steps', -24],
  [at(36) + 6, 'fields-join-l', -80],
  [at(46) + 13, 'fields-join-r', -56],
  [at(47) + 5, 'fields-props', -56],
];

const LEVEE = [
  [at(47) + 12, 'rice-a'],
  [at(48) + 12, 'rice-b'],
  [at(50) + 10, 'grass'],
  [at(51) + 2, 'fields-seep', -26],
  [at(48) + 1, 'fields-curtain-b', -38],
  [at(49) + 1, 'fields-vine-3', -20],
  [at(51) + 6, 'rice-b'],
  [at(54), 'fields-post-shored', -78],
  [at(54) + 2, 'fields-beam', -37],
  [at(54) + 2, 'fields-clods', -48],
  [at(56) - 1, 'fields-plug', -19],
  [at(53) + 5, 'terrace-creeper-2', -27],
  [at(60) + 12, 'fields-tarp', 'behind'],
  [at(61) + 12, 'fields-hearth'],
  [at(56) + 9, 'fields-vine-2', -31],
  [at(58) + 4, 'raid-bedrolls-1'],
  [at(61) + 7, 'fields-post-levee', -80],
  [at(59) + 8, 'raid-sack-0'],
  // the levee's crest goes on over the boats' landing, and the dog lies on it
  [at(62) + 12, 'fields-paddle'],
  [at(64) + 9, 'fields-bank-short', -29],
  [at(65) + 1, 'fields-roots-b', 14],
  [at(65), 'fields-dog', 'top'],
  [at(71) + 2, 'fields-net', 'behind'],
  [at(69), 'kingfisher-shy', 65],
  [at(70), 'grass'],
  [at(67), 'fields-post-slid', -56],
  // where the bank the canal's levee begins with has slid into the flood
  [at(73) + 7, 'fields-toe', -48],
];

export const FIELDS_DRESS = [...LANDING, ...FIRST_DIKE, ...BREACH, ...SLUICE, ...LEVEE];
