import { each, inWall, overLip, strew } from './20-banteay-srei-dress-kit.js';

const DIKE = [
  ...strew(['moat-0', 'moat-10', 'moat-1', 'moat-5', 'moat-0', 'moat-9'], [-290, 140], 26),
  ...strew(['moat-1', 'moat-10', 'moat-0', 'moat-11'], [176, 236], 20),
  ...strew(['moat-0', 'moat-10', 'moat-5'], [266, 300], 16),
  [-220, 'moat-8'],
  [-100, 'moat-3'],
  [-70, 'moat-7'],
  [-30, 'frog'],
  [18, 'moat-4'],
  [140, 'frog'],
  [206, 'moat-8'],
  ...each('moat-10', [104, 136], 'top'),
];

const CAUSEWAY = [
  [400, 'posts-run', 'behind'],
  [470, 'posts-run', 'behind'],
  [880, 'posts-run', 'behind'],
  ...each('torch', [320, 548, 820, 990, 1132]),
  ...strew(['moat-10', 'moat-0', 'moat-11', 'moat-5', 'moat-10'], [330, 552], 24),
  ...strew(['moat-10', 'moat-1', 'moat-5'], [596, 636], 18),
  ...strew(['moat-11', 'moat-10'], [676, 716], 18),
  ...strew(['moat-0', 'moat-10', 'moat-11', 'moat-5'], [862, 960], 22),
  [336, 'offer-3'],
  [452, 'raid-4'],
  [470, 'raid-3'],
  [492, 'raid-10'],
  [940, 'raid-9'],
  [1010, 'offer-2'],
  [1050, 'offer-0'],
  ...strew(['moat-10', 'moat-1', 'moat-0', 'moat-11'], [1000, 1152], 26),
  [1080, 'gate-east', 'behind'],
  ...each('moat-10', [420, 456], 'top'),
  ...each('moat-5', [936], 'top'),
];

const FACES = [
  ...overLip(
    [340, 404, 498, 600, 700, 880, 1000, 1100],
    ['vine-1', 'vine-0', 'vine-2'],
    [30, 20, 40],
  ),
  ...inWall([
    [372, 'spout', 40],
    [530, 'crack-1', 46],
    [620, 'moss-0', 14],
    [910, 'crack-0', 40],
    [1030, 'spout', 52],
    [1120, 'moss-1', 22],
    // where the moat's laterite gives way to the wall's block (the road's stone changes on the
    // join's middle, offset 1302) a carved pilaster stands in the face, so the change has a reason
    [1294, 'seam-pilaster', 73],
  ]),
];

// a pool's floor is its deep bed (moats.js), so what floats is raised to the water's line, 12
// under the road
const SPAN = [
  [616, 'moat-6'],
  [616, 'kingfisher', 22],
  [700, 'moat-6'],
  ...each('lotus-pad-0', [568, 652, 742, 818], 146),
  ...each('lotus-pad-1', [584, 664, 836], 146),
  ...each('lotus-bud', [576, 658, 828], 147),
  ...each('cattail', [564, 852], 147),
  [784, 'heron'],
  [650, 'flies', 160],
  [620, 'gantry-moat', 'behind'],
];

export const MOAT_DRESS = [...DIKE, ...CAUSEWAY, ...FACES, ...SPAN];
