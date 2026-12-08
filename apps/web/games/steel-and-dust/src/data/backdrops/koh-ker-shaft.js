const COPY = 410;
const STONE = { 'shaft-low': 'tier', 'shaft-high': 'top' };

// the pyramid's wall the lifts climb, copy over copy from `from`: corner stones down its open left
// edge, and at each join the lip of the next tier up, of the stone above it
export const wall = (names, from) => [
  ...names.map((name, i) => ({ name, from: from + i * COPY, x: 154 })),
  ...names.map((name, i) => ({
    name: `shaft-corner-${STONE[name]}`,
    from: from + i * COPY,
    x: 134,
  })),
  ...names.slice(1).map((name, i) => ({
    name: `shaft-lip-${STONE[name]}`,
    from: from + (i + 1) * COPY - 11,
    x: 151,
  })),
];

// what passes once on a shaft's wall: the looters' plank ledge with its lamp and crowbar, a rope's
// end swinging from a tier's lip, and a swift sat in a niche that leaves it as the ride comes by
export const ledge = (from, x) => ({ name: 'dress/shaft-ledge', from, x });

export const rope = (from, x) => ({
  name: 'dress/shaft-rope-0',
  frames: [0, 1, 2, 1].map((frame) => `dress/shaft-rope-${frame}`),
  period: 9,
  from,
  x,
});

export const swift = (from, x, flies) => ({
  name: 'dress/swift-0',
  frames: [0, 1, 2].map((frame) => `dress/swift-${frame}`),
  period: 4,
  from,
  x,
  flies,
});

export const swiftNiche = (from, x) => [
  { name: 'dress/tier-niche', from, x },
  swift(from + 3, x + 5, { at: 100, dx: -1.4, dy: -0.5 }),
];
