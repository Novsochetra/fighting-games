// the flood parts round the feet of the old water gate, the last boards' piles and the drowned tree
const STONES = [456, 531, 598, 693, 735, 828, 916];

const ring = [0, 1, 2, 3].map((frame) => `canal-ring-${frame}`);
const wash = [0, 1, 2, 3, 4, 5].map((frame) => `canal-wash-${frame}`);

const beats = (name) => [0, 1, 2, 3].map((frame) => `canal-${name}-${frame}`);

export const RINGS = [...ring, ...wash, ...beats('trickle'), ...beats('net-drip'), ...beats('mat')];

// rain off the gate's kerb, down its bricks and through the arch, and what drips from the net under the
// last boards
const FALLING = [
  { frames: beats('trickle'), x: 482, y: 127, period: 4 },
  { frames: beats('net-drip'), x: 714, y: 166, period: 9 },
];
// water hyacinth in flower lies between the lane and the eye, dark before the hulls that go by it
const MAT = { frames: beats('mat'), x: 446, y: 184, period: 26, parallax: 1.1 };

// the ferry's own wash: a curl off her stem and broken water behind her stern. Each frame stands as
// many ticks as she sails px, so what she leaves lies still on the water
const WASH = { frames: wash, x: 34, y: -6, onWater: true, aboard: true, underWay: true, period: 5 };

const RINGED = STONES.map((x, i) => ({
  frames: ring,
  x,
  y: -9,
  onWater: true,
  period: 13,
  phase: i * 19,
  alpha: 0.75,
}));

export const CANAL_RINGS = [
  { kind: 'loops', plane: 'front', loops: [MAT, WASH] },
  { kind: 'loops', plane: 'road', loops: [...RINGED, ...FALLING] },
];
