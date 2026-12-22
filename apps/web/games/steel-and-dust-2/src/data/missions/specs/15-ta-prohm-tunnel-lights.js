// the Root Tunnels' light: the dark of under the ground, lifted where daylight falls through the
// holes in the ceiling and the arch, the gallery's lamps, and amber from the lift (src/render/lights/)
export const TUNNEL_LIGHTS = [
  { kind: 'wash', color: 'dark', from: -300, to: 1152, alpha: 0.28, cut: true },
  {
    kind: 'cone',
    at: 120,
    topRise: 136,
    floorRise: 0,
    topWidth: 40,
    floorWidth: 64,
    alpha: [0.3, 0.12],
    pool: 0.22,
  },
  {
    kind: 'cone',
    at: 376,
    topRise: 144,
    floorRise: 64,
    topWidth: 40,
    floorWidth: 56,
    alpha: [0.3, 0.12],
    pool: 0.22,
  },
  {
    kind: 'cone',
    at: 864,
    topRise: 152,
    floorRise: 0,
    topWidth: 56,
    floorWidth: 96,
    alpha: [0.3, 0.12],
    pool: 0.22,
  },
  // the gallery's lamps each throw a pool of amber on the wall and the floor under them
  ...[260, 340, 430, 510].map((at) => ({
    kind: 'wash',
    color: 'amber',
    from: at - 14,
    to: at + 14,
    topRise: 124,
    bottomRise: 64,
    alpha: 0.12,
  })),
  // the arch's daylight, and amber from the lift down the passage, brighter once it is lit
  { kind: 'wash', color: 'arch', from: 858, to: 918, topRise: 72, bottomRise: 0, alpha: 0.12 },
  {
    kind: 'wash',
    color: 'amber',
    from: 960,
    to: 1152,
    topRise: 216,
    bottomRise: -32,
    alpha: 0,
    alphaTo: 0.12,
    litAlpha: 0.04,
    litAlphaTo: 0.2,
  },
];
