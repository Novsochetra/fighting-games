import { PLATFORM_SPRITES } from '../../../../src/data/platform-sprites.js';

// the kinds of thing a scene's editor can pick, by the list each is written in: which fields of an
// entry are its place along the road (`x`) and which its height (`y`), rising upward unless the
// field counts down the screen (`down`), and why one that cannot be raised cannot. A piece set on a
// ledge, hung or set behind keeps that and is lifted by a field after it (tile-layout.js)

const dressHeight = (entry) => ({ paths: [[typeof entry[2] === 'string' ? 3 : 2]] });

const jarHeight = (entry) => ({ paths: [[entry[2] === 'top' ? 3 : 2]] });

const hasLegs = (entry) => Boolean(PLATFORM_SPRITES[entry.kind]?.legs);

// a deck on legs is lifted with its legs, which keep their length (`legsUp`, platforms.js)
const deckHeight = (entry) => ({
  paths: [['top' in entry ? 'top' : 'rise'], ...(hasLegs(entry) ? [['legsUp']] : [])],
});

// a cover set on the highest surface keeps to it; any other is raised by its `where`
const coverHeight = (entry) =>
  entry[2]?.where === 'top'
    ? { paths: [], note: 'It stands on the highest surface under it, so it only moves sideways.' }
    : { paths: [[2, 'where']] };

// a fence written as its place alone becomes [place, height] once raised (layoutOnRoad)
const fenceHeight = (entry) =>
  typeof entry === 'number' ? { paths: [], becomesList: true } : { paths: [[1]] };

// a wall's heights are always written, a rise of 0 too
const wallHeight = () => ({ paths: [[2], [3]], written: true });

// a hollow is its underside's rise, and its floor's if it has one of its own
const hollowHeight = (entry) => ({
  paths: entry.length > 3 ? [[2], [3]] : [[2]],
  written: true,
});

export const KINDS = {
  dress: { label: 'Dressing', x: [[0]], height: dressHeight, name: (entry) => entry[1] },
  covers: { label: 'Cover', x: [[0]], height: coverHeight, name: (entry) => entry[1] },
  platforms: {
    label: 'Deck',
    x: [['at']],
    height: deckHeight,
    width: ['width'],
    name: (entry) => entry.kind,
  },
  breakables: { label: 'Jar', x: [[0]], height: jarHeight, name: (entry) => entry[1] },
  fences: {
    label: 'Fence',
    x: (entry) => [typeof entry === 'number' ? [] : [0]],
    height: fenceHeight,
    name: (entry) => (typeof entry[2] === 'string' ? entry[2] : (entry[2]?.look ?? 'fence')),
  },
  // it moves with the shores that hold it up, so a copy would leave its own behind
  topples: {
    label: 'Topple',
    x: (entry) => [['at'], ...(entry.shores ?? []).map((_, i) => ['shores', i, 'at'])],
    height: () => ({ paths: [['top']] }),
    name: (entry) => entry.look,
    copies: false,
  },
  blocks: {
    label: 'Block',
    x: [[0], [1]],
    height: wallHeight,
    name: () => 'block',
  },
  hollows: {
    label: 'Hollow',
    x: [[0], [1]],
    height: hollowHeight,
    name: () => 'hollow',
  },
  backs: {
    label: 'Back wall',
    x: [[0], [1]],
    height: wallHeight,
    name: (entry) => (typeof entry[4] === 'string' ? entry[4] : 'back wall'),
  },
  layers: {
    label: 'Painted layer',
    x: [['shiftX']],
    height: () => ({ paths: [['offsetY']], down: true }),
    name: (entry) => entry.name,
  },
};

// fields a thing need not write: set back to 0 they are taken away again
export const UNWRITTEN_AT_ZERO = new Set(['shiftX', 'offsetY', 'legsUp']);

export function xPaths(list, entry) {
  const { x } = KINDS[list];

  return typeof x === 'function' ? x(entry) : x;
}

// the lists the editor picks from unless told otherwise: walls are big and stand behind
// everything, so they would take every click on the open ground
export const PICKED_AT_FIRST = [
  'dress',
  'covers',
  'platforms',
  'breakables',
  'fences',
  'topples',
  'layers',
];

// a copy goes this far to the right of what it was copied from, so it is seen apart from it
export const COPY_STEP = 16;
