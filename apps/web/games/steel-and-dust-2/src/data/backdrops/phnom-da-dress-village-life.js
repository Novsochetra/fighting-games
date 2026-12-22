// one that plays the pictures of another folder's animal on a beat of its own: a long rest and a short
// habit, never the same few ticks over
const idling = (name, picture, { order, period, sink = 2, ...rest }) => {
  const frames = order.map((frame) => `dress/${picture}-${frame}`);

  return [name, { file: frames[0], frames, period, sink, ...rest }];
};

const REST = [0, 0, 0, 0, 0, 0];

const IDLING = [
  idling('cat-watch', 'village/cat-watch', {
    order: [...REST, 1, 2, 1, 0, 1, 2, 1, ...REST, 0, 0, 1, 1],
    period: 7,
  }),
  idling('rooster-bobbing', 'rooster', { order: [...REST, 1, 0, 1, 1, 0, 0, 0, 0, 1], period: 8 }),
  idling('hen-in-coop', 'hen-coop', { order: [...REST, 1, 1, 0, 1, 0, 0, 0, 1, 1, 0], period: 9 }),
  idling('piglet-cold', 'piglet', { order: [0, 1, 0, 1, 0, 1, ...REST, ...REST, 1, 1], period: 5 }),
];

// it breathes at its throat, then leaps for the post as a hero lands beside it
const FROG = {
  file: 'dress/frog-0',
  frames: ['frog-0', 'frog-1', 'frog-leap-0', 'frog-leap-1'].map((name) => `dress/${name}`),
  period: 6,
  sink: 2,
  bolts: { rests: 2, restPeriod: 21, wings: 1, near: 44, speed: 2.4, rise: 0.4, ticks: 34 },
};

// what sits the storm out, each on a beat of its own, and leaves as a hero comes under it
const perched = (name, bird, { order, sink = 0, ...bolts }) => {
  const frames = [...order, 3, 4].map((frame) => `dress/village/${bird}-${frame}`);

  return [
    name,
    {
      file: frames[0],
      frames,
      period: 5,
      sink,
      bolts: { rests: order.length, wings: 2, ...bolts },
    },
  ];
};

const PERCHED = [
  perched('dove-left', 'dove', {
    order: [0, 0, 1, 1, 1, 0, 2, 2],
    sink: 1,
    restPeriod: 27,
    near: 58,
    speed: 2.3,
    rise: 0.6,
  }),
  perched('dove-right', 'dove', {
    order: [1, 1, 2, 2, 1, 1, 1, 0],
    sink: 1,
    restPeriod: 34,
    near: 36,
    speed: 2.8,
    rise: 1.1,
  }),
  perched('bee-eater', 'bee-eater', {
    order: [0, 0, 1, 0, 2, 2, 0, 1],
    restPeriod: 22,
    near: 60,
    speed: 3.2,
    rise: 0.5,
  }),
];

const doveFrames = (order) => ({
  file: `dress/village/dove-${order[0]}`,
  frames: order.map((frame) => `dress/village/dove-${frame}`),
});

const WINGBEATS = 6;

// the one that gives the raider behind the market's jars away (`DOVE_TELL` in the zone's spec), and
// beats up out of the picture
const TELLS = [
  ['dove-watch', doveFrames([0, 1, 1, 2, 2, 1])],
  ['dove-flight', doveFrames(Array(WINGBEATS).fill([3, 4]).flat())],
];

export const VILLAGE_LIFE = [...IDLING, ...PERCHED, ...TELLS, ['frog-perched', FROG]];
