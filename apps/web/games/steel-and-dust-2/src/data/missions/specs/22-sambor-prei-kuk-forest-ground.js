// the forest's ground made of big blocks: laterite masses set into its cobbled faces (their tops 6
// under the walk line), broken lips over each step with teeth and roots under them, humps lifting
// its long runs, the tunnel's pillar and shoring and the teeth under its two decks. A number is the rise
// of the piece's foot over the ground there (concepts/stages/sambor-prei-kuk/scripts/
// sp_zone_forest_masses.py says where each piece's walk row is)
const FACES = [
  [-236, 'fo-mass-d', -28],
  [-128, 'fo-mass-b', -34],
  [14, 'fo-mass-a', -42],
  [112, 'fo-mass-c', -54],
  [176, 'fo-mass-b', -34],
  [348, 'fo-mass-g', -28],
  [398, 'fo-mass-h', -54],
  [446, 'fo-mass-i', -34],
  [628, 'fo-mass-d', -28],
  [820, 'fo-mass-f', -25],
  [881, 'fo-mass-j', -40],
  [946, 'fo-mass-k', -44],
  [1012, 'fo-mass-a', -42],
  [1090, 'fo-mass-e', -48],
  // the shore past the camp, as far as the great trunk the moat's ride begins behind
  [1156, 'fo-mass-b', -34],
  [1214, 'fo-mass-h', -54],
  [1270, 'fo-mass-i', -34],
  // the fronts of the creek's deck and the tunnel's, under their walk lines
  [228, 'fo-mass-d', 53],
  [262, 'fo-mass-l', 56],
  [312, 'fo-mass-f', 55],
  [676, 'fo-mass-g', 37],
  [752, 'fo-mass-f', 39],
];

const LIPS = [
  [188, 'fo-lip-r-a', -25],
  [204, 'fo-lip-l-b', 55],
  [332, 'fo-lip-r-a', 55],
  [366, 'fo-lip-l-a', -25],
  [588, 'fo-lip-l-b', -25],
  [622, 'fo-lip-l-a', -25],
  [652, 'fo-lip-l-b', 39],
  [780, 'fo-lip-r-a', 39],
  [812, 'fo-lip-l-b', -25],
  [830, 'fo-lip-r-b', -25],
  [990, 'fo-lip-l-a', -25],
  [1068, 'fo-lip-l-b', -25],
  [1100, 'fo-lip-r-b', -25],
  [1180, 'fo-lip-l-a', -25],
  [1244, 'fo-lip-r-a', -25],
];

const HUMPS = [
  [-262, 'fo-hump-c', -6],
  [-176, 'fo-hump-b', -6],
  [-64, 'fo-hump-a', -6],
  [44, 'fo-hump-b', -6],
  [430, 'fo-hump-a', -6],
  [630, 'fo-hump-b', -6],
  [700, 'fo-hump-b', 58],
  [944, 'fo-hump-c', -6],
  [1040, 'fo-hump-b', -6],
  // dry creek stones, their tops in the sun, on the gully's bed
  [500, 'fo-hump-b', -8],
  [548, 'fo-hump-a', -8],
];

const UNDER = [
  [228, 'fo-teeth-a', 43],
  [306, 'fo-teeth-b', 43],
  [668, 'fo-teeth-b', 30],
  [738, 'fo-teeth-a', 30],
  [700, 'fo-pillar-a', -3],
  [770, 'fo-pillar-b', -3],
];

// the gully's far bank: its boulders, ferns and root over the plain wall behind the gully
const FAR_BANK = [[524, 'fo-bank', 'behind', 2]];

export const FOREST_GROUND = [...FAR_BANK, ...FACES, ...UNDER, ...LIPS, ...HUMPS];
