export const GLINT_SPRITES = [0, 1, 2, 3].map((frame) => `canal-glint-${frame}`);

// the middle water's houses (`canal-near`, its parallax) show their lit windows on it in broken columns,
// laid over the flood's own strip, which hides what is on the layer: each window's middle, and the
// camera's offset as its lamp is lit (`HOME_LAMPS` of the scene) or, if that is later, as the drowned
// tree has gone by before it, or its light would lie across the tree's feet
const WINDOWS = [
  { x: 580, from: 730, alpha: 0.85 },
  { x: 568, from: 752, alpha: 0.6 },
  { x: 620, from: 655, alpha: 0.95 },
  { x: 722, from: 560, alpha: 0.7 },
  { x: 705, from: 600, alpha: 0.8 },
  { x: 732, from: 0, alpha: 1 },
  { x: 762, from: 690, alpha: 0.9 },
];

const columns = WINDOWS.map(({ from, ...window }, i) => ({
  ...window,
  frames: GLINT_SPRITES,
  y: 180,
  parallax: 0.5,
  period: 9,
  phase: i * 5,
  flip: i % 2 === 1,
  comesOn: [from, from + 14],
}));

// and the far landing's two lamps, the one's seen under the dugout tied up beneath the boards
const LANDING = [
  { frames: GLINT_SPRITES, x: 1124, y: 200, period: 9 },
  { frames: GLINT_SPRITES, x: 1186, y: 199, period: 8, flip: true },
];

export const CANAL_GLINTS = [
  { kind: 'loops', plane: 'road', loops: columns },
  { kind: 'loops', plane: 'front', loops: LANDING },
];
