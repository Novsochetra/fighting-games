const playing = (name) => [0, 1, 2, 3].map((frame) => `${name}-${frame}`);

// what stands in the canal, turned over on the water nearer than the hulls: each picture's middle
const STANDING = [
  ['jetty', 321],
  ['gate', 527],
  ['stub', 710],
  ['snag', 887],
  ['stage-near', 54],
  ['stage-far', 1160],
];
const mirrors = STANDING.map(([name, x], i) => ({
  frames: playing(`canal-mirror-${name}`),
  x,
  y: 197,
  period: 11,
  phase: i * 7,
}));

// the straw break in the cloud lies on the water beyond the hulls and before them, till the slate has
// taken the sky
const straw = (which, y) => ({
  frames: playing(`canal-straw-${which}`),
  x: 230,
  y,
  period: 14,
  parallax: 0.6,
  comesOn: [340, 90],
});

export const CANAL_MIRRORS = [
  { kind: 'loops', plane: 'road', loops: [straw('beyond', 187)] },
  { kind: 'loops', plane: 'front', loops: [...mirrors, straw('near', 201)] },
];

export const MIRROR_SPRITES = [
  ...STANDING.map(([name]) => `canal-mirror-${name}`),
  'canal-straw-beyond',
  'canal-straw-near',
].flatMap(playing);
