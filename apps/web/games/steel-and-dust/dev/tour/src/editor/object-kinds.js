// the kinds of thing a scene's editor can pick, by the zone list each is written in: which fields of
// an entry are its place along the road (`x`) and which its height (`y`, rising upward), and why
// one that cannot be raised cannot

const WHY_NOT_RAISED = {
  behind: 'It stands on the ground behind the others; untick Behind to raise it.',
  top: 'It stands on the highest ledge under it, so it only moves sideways.',
  hang: 'It hangs from what is over it, so it only moves sideways.',
  sky: 'It hangs from the top of the screen, so it only moves sideways.',
};

function dressHeight(entry) {
  const where = entry[2];

  return where === undefined || typeof where === 'number'
    ? { paths: [[2]], note: '' }
    : { paths: [], note: WHY_NOT_RAISED[where] ?? '' };
}

function deckHeight(entry) {
  return { paths: [['top' in entry ? 'top' : 'rise']], note: '' };
}

const sideways = (note) => () => ({ paths: [], note });

export const KINDS = {
  dress: { label: 'Dressing', x: [[0]], height: dressHeight, name: (entry) => entry[1] },
  covers: {
    label: 'Cover',
    x: [[0]],
    height: sideways('A cover stands where its picture says; it only moves sideways.'),
    name: (entry) => entry[1],
  },
  platforms: {
    label: 'Deck',
    x: [['at']],
    height: deckHeight,
    width: ['width'],
    name: (entry) => entry.kind,
  },
  breakables: {
    label: 'Breakable',
    x: [[0]],
    height: sideways('It stands on the ground or the deck over it; it only moves sideways.'),
    name: (entry) => entry[1],
  },
  fences: {
    label: 'Fence',
    x: [[]],
    height: sideways('A fence stands on the ground; it only moves sideways.'),
    name: () => 'fence',
  },
  blocks: {
    label: 'Block',
    x: [[0], [1]],
    height: () => ({ paths: [[2], [3]], note: '' }),
    name: () => 'block',
  },
  backs: {
    label: 'Back wall',
    x: [[0], [1]],
    height: () => ({ paths: [[2], [3]], note: '' }),
    name: (entry) => (typeof entry[4] === 'string' ? entry[4] : 'back wall'),
  },
};

// the lists the editor picks from unless told otherwise: walls are big and stand behind
// everything, so they would take every click on the open ground
export const PICKED_AT_FIRST = ['dress', 'covers', 'platforms', 'breakables', 'fences'];

// a copy goes this far to the right of what it was copied from, so it is seen apart from it
export const COPY_STEP = 16;
