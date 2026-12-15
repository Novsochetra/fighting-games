// the kinds of thing a scene's editor can pick, by the list each is written in: which fields of an
// entry are its place along the road (`x`) and which its height (`y`), rising upward unless the
// field counts down the screen (`down`), and why one that cannot be raised cannot. A piece set on a
// ledge, hung or set behind keeps that and is lifted by a field after it (tile-layout.js)

const dressHeight = (entry) => ({ paths: [[typeof entry[2] === 'string' ? 3 : 2]] });

const jarHeight = (entry) => ({ paths: [[entry[2] === 'top' ? 3 : 2]] });

const deckHeight = (entry) => ({ paths: [['top' in entry ? 'top' : 'rise']] });

const sideways = (note) => () => ({ paths: [], note });

export const KINDS = {
  dress: { label: 'Dressing', x: [[0]], height: dressHeight, name: (entry) => entry[1] },
  covers: {
    label: 'Cover',
    x: [[0]],
    height: sideways('A cover is written by its kind of cover, so it only moves sideways.'),
    name: (entry) => entry[1],
  },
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
    x: [[]],
    height: sideways('A fence of stakes stands on the ground; it only moves sideways.'),
    name: () => 'fence',
  },
  blocks: {
    label: 'Block',
    x: [[0], [1]],
    height: () => ({ paths: [[2], [3]] }),
    name: () => 'block',
  },
  backs: {
    label: 'Back wall',
    x: [[0], [1]],
    height: () => ({ paths: [[2], [3]] }),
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
export const UNWRITTEN_AT_ZERO = new Set(['shiftX', 'offsetY']);

// the lists the editor picks from unless told otherwise: walls are big and stand behind
// everything, so they would take every click on the open ground
export const PICKED_AT_FIRST = ['dress', 'covers', 'platforms', 'breakables', 'fences', 'layers'];

// a copy goes this far to the right of what it was copied from, so it is seen apart from it
export const COPY_STEP = 16;
