// a letter to a screen pixel: o the outline, M m L the mane's curls, their shade and light, F f W the
// face, E the eye, N the nose, R the mouth, T the teeth
const TOP = [
  '.....oooo...........',
  '...ooMLMMoooo.......',
  '..oMLMmMLMofFo......',
  '.oMmMLMmMLoFfooo....',
  '.oLMmMLMmMMoFFFFo...',
  'oMLMmMLMmMLFWWWFFo..',
  'oMmMLMmMLMFooFFWFFoo',
  'oLMmMLMmMFoEEoFFWNNo',
  'oMLMmMLMmLFooFFFFNNo',
];

export const LION_HEADS = {
  // the Roarer's mouth is wide open
  singha: [
    ...TOP,
    'oMmMLMmMLMfFFFFFFFFo',
    'oLMmMLMmMMfFFTRRRTo.',
    '.oMLMmMLMmfFRRRRRo..',
    '.oMmMLMmMLfFRRRRo...',
    '..oLMmMLMmffTRRTRo..',
    '..oMLMmMLMmfFFFFFo..',
    '...ooMLMmMMoffffo...',
    '.....ooooooooooo....',
  ],
  // the Watcher's is shut on two blunt fangs
  singhaMoss: [
    ...TOP,
    'oMmMLMmMLMfFFFFFFFFo',
    'oLMmMLMmMMfFFFFFFFfo',
    '.oMLMmMLMmfFoooooooo',
    '.oMmMLMmMLffFTFFTfo.',
    '..oLMmMLMmmfFFFFfo..',
    '..oMLMmMLMMoffffo...',
    '...ooMLMmMo.oooo....',
    '.....ooooo..........',
  ],
};

const FACE = {
  o: '#17110f',
  F: '#c9bd9a',
  f: '#8d8268',
  W: '#efe6c8',
  N: '#3b2a24',
  R: '#6e2018',
  T: '#fff6de',
};

export const LION_HEAD_COLORS = {
  // rust-orange lichen on the Roarer's mane, moss on the Watcher's
  singha: { ...FACE, E: '#ffb83c', M: '#b8672f', m: '#7c3f22', L: '#e2954f' },
  singhaMoss: { ...FACE, E: '#ffb83c', M: '#6d8045', m: '#435232', L: '#9fae66' },
  stone: {
    o: '#17181d',
    F: '#8d9096',
    f: '#64676e',
    W: '#a9acb1',
    E: '#3c3e45',
    N: '#33353b',
    R: '#2b2d33',
    T: '#8d9096',
    M: '#777a81',
    m: '#55585f',
    L: '#93969c',
  },
};
