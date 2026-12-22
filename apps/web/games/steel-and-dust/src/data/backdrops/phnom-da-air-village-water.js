// thin streams off the long roof's combed ends, falling before the veranda
const eaves = [392, 417, 446, 463, 508, 531].map((x, i) => ({
  frames: ['eave-0'],
  x,
  y: 104,
  alpha: 0.5,
  phase: i * 23,
  fall: { to: 136, speed: 3 },
}));

// what still runs out of the lift net, its bag over the flood
const netDrips = [712, 719, 727].map((x, i) => ({
  frames: ['eave-0'],
  x,
  y: [108, 113, 117][i],
  alpha: 0.6,
  phase: i * 29,
  fall: { speed: 2.6 },
}));

const SPOUT = 'dress/village/spout';
const CROWN = [0, 1, 2].map((frame) => `dress/village/jar-crown-${frame}`);
const FROTH = [0, 1, 2, 3].map((frame) => `froth-20-${frame}`);

// rain off the split bamboos: the one under the long house's floor pours into the flood, which rises to
// meet it, the one under the headman's eave into his water jar
export const VILLAGE_SPOUTS = [
  {
    frames: [SPOUT],
    x: 374,
    y: 149,
    fall: { speed: 2.4, foam: { frames: FROTH, period: 6, sink: 1 } },
  },
  {
    frames: ['ring-0', 'ring-1', 'ring-2', 'ring-3'],
    x: 375,
    y: 0,
    onWater: true,
    period: 9,
  },
  {
    frames: [SPOUT],
    x: 921,
    y: 71,
    fall: { to: 80, speed: 1.6, foam: { frames: CROWN, period: 7, sink: 1 } },
  },
];

// before the road: the roof's own streams and what the net loses
export const VILLAGE_RUNOFF = [...eaves, ...netDrips];

export const VILLAGE_WATER_FX = [SPOUT, ...CROWN];
