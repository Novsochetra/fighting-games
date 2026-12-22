import { MOAT_COURT } from './22-sambor-prei-kuk-moat-court.js';

// heights over the moat's floor (-16) of the gate platform and of the raiders' stage over the palace wall
const ON_GATE = 64;
const ON_STAGE = 112;
// how far the arches' feet go down under the moat's floor, into the water
const IN_WATER = -10;

// the road in from the raft: the lit moat through the slipped quay's arch, its coping stone in the
// dip, lotus and the stump of a pier in the water behind
const ROAD_IN = [
  [-108, 'mo-quay-arch', -48],
  [-54, 'mo-coping-fallen'],
  [-42, 'mo-stump', 'behind', 3],
  [-92, 'pass-lotus', 'behind', -17],
  [-76, 'mo-grass-sway'],
  [-24, 'mo-reeds'],
  [-14, 'wall-fern-b', -4],
];

// the landing from the raft: canoes stacked under the raiders' lookout, a mooring post, the jetty's
// torch at the water, a lamp in a niche of the bank; only dark reeds and stones in its near corner
const LANDING = [
  [40, 'palms', 'behind'],
  [96, 'mo-bamboo', 'behind'],
  [10, 'mo-reeds'],
  [24, 'mo-laterite'],
  [46, 'mo-rope-post'],
  [84, 'mo-face-landing', -56],
  [100, 'mo-niche', -20],
  [72, 'wall-root-b', -6],
  [126, 'fall-32', -30],
  [56, 'fall-48', -46],
  [128, 'torch'],
  [112, 'mo-pot-wide'],
  [152, 'mo-dove', 'top'],
  [112, 'dove-off', 'top'],
  [66, 'butterfly', 40],
];

// the sugar palm that grew up out of the broken span's last pier and leans out over the gap; its three
// pictures stand by one spot, sixteen rows under its foot
const PALM = 345;

// the causeway on its arches, the water lit under them, the broken span beyond: a heap of the fallen
// arch and its last pier, a springer still on it
const CAUSEWAY = [
  [380, 'mo-grass', 'behind'],
  [PALM, 'mo-palm', 'behind', 17],
  [PALM, 'mo-palm-crown', 74],
  [224, 'mo-causeway', IN_WATER],
  [170, 'egret'],
  [214, 'mo-lotus'],
  [282, 'mo-reeds'],
  [206, 'mo-grass', 'top'],
  [186, 'candles', 'top'],
  [237, 'kingfisher-small', 105],
  [168, 'fall-24', 48],
  [292, 'fall-32', 48],
  [236, 'dragonfly', 10],
  [380, 'mo-last-pier', -50],
  [378, 'mo-palm-foot', -22],
  // what is left of the arch that stood there
  [318, 'mo-laterite', 2],
  [408, 'mo-lotus-turned'],
  [340, 'mo-reeds'],
];

// the gate platform: its culvert's vault, the flying palace wall on it under the raiders' stage; the
// quay the tower shell leans from, and the inner arm it will bridge
const GATE = [
  [507, 'mo-culvert', IN_WATER],
  [511, 'mo-culvert-flame', 14],
  [604, 'mo-quay', -48],
  [508, 'mo-palace-gate', ON_GATE + 2],
  [452, 'hang-creep', 'hang'],
  [562, 'mo-creeper', 'hang'],
  [436, 'mo-grass', ON_GATE],
  [494, 'mo-grass', ON_GATE],
  [511, 'mo-pot-wide', ON_GATE],
  [535, 'dove', ON_STAGE],
  [486, 'dove-off', ON_STAGE],
  [434, 'fall-48', 16],
  [582, 'fall-32', 32],
  [648, 'mo-pads'],
  [712, 'mo-lotus'],
  [728, 'egret-wary'],
  [744, 'mo-reeds'],
  [616, 'fall-24', -22],
  [690, 'dragonfly-wary', 14],
];

// the copings' long runs broken up: a stone of each slipped in its bed, moss and fern over their lips, grass
// in their joints
const LIPS = [
  [222, 'mo-slab-west', 51],
  [518, 'mo-slab-east', 51],
  [16, 'mo-grass'],
  [172, 'wall-moss-b', 58],
  [240, 'mo-grass', 'top'],
  [278, 'wall-fern-a', 56],
  [462, 'wall-moss-a', 58],
  [540, 'wall-fern-b', 54],
];

export const MOAT_DRESS = [...ROAD_IN, ...LANDING, ...CAUSEWAY, ...GATE, ...LIPS, ...MOAT_COURT];
