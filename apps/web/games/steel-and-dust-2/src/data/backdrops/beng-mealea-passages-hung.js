// the roots that hang before a wall a lamp has turned warm (bm_scene_pass_hung.py). The lamps' rounds are
// meant for the stones and would turn a root red, so these come after them, warm by themselves, and
// dark again while her light has the lamp low: [the middle, the top row, the lamp, how long a sway is]
const HUNG = [
  [112, 24, 0, 44],
  [214, 40, 1, 41],
  [250, 32, 1, 38],
  [842, 32, 5, 47],
];
const LIGHTS = ['lit', 'dark'];

const named = (root, light) => [0, 1, 0, 2].map((turn) => `pass-hung-${root}-${light}-${turn}`);

export const HUNG_ROOTS = HUNG.map(([x, y, lamp, period], root) => ({
  frames: named(root, 'lit'),
  x,
  y,
  period,
  lamp,
  dim: [[0.42, named(root, 'dark')]],
}));

export const HUNG_PICTURES = [
  ...new Set(HUNG.flatMap((_, root) => LIGHTS.flatMap((light) => named(root, light)))),
];
