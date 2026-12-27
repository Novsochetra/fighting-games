const beats = (name, order) => order.map((i) => `road/${name}-${i}`);

const stirs = (name, order, period) => ({
  file: `road/${name}-0`,
  frames: beats(name, order),
  period,
});

// it sits, or pecks through its first `rests` frames, and is off up and ahead as a hero comes `near`
const bolts = (name, order, { restPeriod = 40, ...flight }) => ({
  ...stirs(name, order, 5),
  sink: 1,
  bolts: { restPeriod, ...flight },
});

const REST = [0, 0, 0, 0, 0];
const SITS = [0, 0, 0];
const FLOCK_SITS = beats('sparrows', [0, 1, 2, 0, 3, 0]);
const FLOCK_FLIES = [0, 1, 2, 3].map((i) => `wall/sparrows-off-${i}`);

// two pigeons on the raiders' gate. They bow by turns and seldom, as a bird with its head down is hard to know: off before
// the gate is fought for, one a beat of its wings after the other
const pigeon = (poses, wings = [1, 2, 3, 2]) =>
  bolts('dove', [...poses, ...wings], {
    ...{ near: 112, perch: 'fence', rests: poses.length, restPeriod: 26, wings: 4 },
  });

export const ROAD_LIFE = {
  squirrel: stirs('squirrel', [...REST, 1, 0, 2, 1, 0], 9),
  // three on the trestle, off on the wing as those of the landing are (preah-khan-wall-life.js)
  sparrows: {
    ...bolts('sparrows', [], { near: 58, rests: FLOCK_SITS.length, restPeriod: 22, wings: 4 }),
    frames: [...FLOCK_SITS, ...FLOCK_FLIES],
  },
  'gate-pigeon': pigeon([...SITS, 'looks', 0, 'picks', ...SITS, 'looks', 0, 0]),
  'gate-pigeon-left': pigeon(
    ['left', 'left', 'left', 'left-picks', ...Array(8).fill('left')],
    [2, 3, 2, 1],
  ),
  // on the wing about its own spot, never over a wall, where two bright specks look like eyes
  'road-butterfly': {
    file: 'baray/butterfly-0',
    frames: ['baray/butterfly-0', 'baray/butterfly-1', 'baray/butterfly-2', 'baray/butterfly-1'],
    period: 4,
    hover: { reach: [14, 6], period: 380 },
  },
};
