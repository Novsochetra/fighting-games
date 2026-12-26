import { colsFrom, groundOf, paintedHollows, spans, vault } from './24-beng-mealea-grid.js';

const col = colsFrom(4);

const WIDTH = 1152;
const GALLERY = 16;
const FLOOD = -16;
const CELLAR = -8;
const CAMP = 40;
const DRAIN = -16;

const GROUND = [
  // the heap he lands on, under the hole he made; it goes on as far to the left as he sees of it while he
  // falls, or the wall before it would show there as a strip
  [-9, 32],
  [5, 24],
  [6, GALLERY],
  // the flooded stretch
  [15, FLOOD],
  [21, -8],
  [22, 0],
  // a stone to step up onto what is left of the hall's floor from
  [24, 8],
  // the cellar under it, the roof that came down through both floors heaped where the day falls, and
  // up into the squeeze
  [25, CELLAR],
  [29, 0],
  [31, CELLAR],
  // under the raiders' shoring the roof's weight has gone through the floor: a broken tread down, the water
  // that stands there, and its far lip whole
  [36, 0],
  [39, -8],
  [40, DRAIN],
  [42, 0],
  [43, 8],
  // the store under the last camp, open where its floor fell in, and the camp's own ground past that
  [44, CELLAR],
  [53, CAMP],
  // down in two great blocks; the rest of the stair has gone through into the drain that runs under the
  // hoist's hall
  [58, 24],
  [59, 8],
  [60, DRAIN],
  [62, 0],
];

// the vault, lowest over the squeeze and broken where the day comes in: over the heap, the water, the
// hall's middle and the hoist
const VAULT = [
  [6, 7, 152],
  [7, 9, 144],
  [9, 14, 136],
  [14, 15, 144],
  [18, 19, 144],
  [19, 21, 128],
  [21, 23, 136],
  [23, 25, 152],
  [29, 35, 152],
  [35, 36, 120],
  [36, 37, 88],
  [37, 38, 64],
  [38, 43, 48],
  [43, 44, 72],
  [44, 47, 136],
  [47, 52, 144],
  // high over the shelf, so a hero has room to land on it
  [54, 60, 160],
  [60, 61, 144],
];

// the whole zone is one painting (`pass-road`), from the wall before it to past its end, as far as the hoist
// shows it: the kit lays none there
const PAINTED_TO = 88;

export const PASSAGES_GROUND = groundOf(col, GROUND, { before: 200, end: WIDTH });
export const PASSAGES_VAULT = vault(col, VAULT);
export const PASSAGES_HOLLOWS = spans(col, paintedHollows(GROUND, PAINTED_TO));
