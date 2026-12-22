import { MOVING, NO_SHADOW, ON_SHADOW } from './phnom-da-dress-water-pieces.js';

const file = (name, frame) => `dress/${name}-${frame}`;

// a flight is painted on the same sheet as the bird that sits, so both read its frames
const SHEETS = { 'heron-flight': 'heron' };

function moving([name, [order, period, sink]]) {
  const frames = order.map((frame) => file(SHEETS[name] ?? name, frame));

  return [name, { file: frames[0], frames, period, sink }];
}

// one frame of a lamp, still, for where the scene's halo is to breathe on its flames (`lit`): a
// piece that plays its frames gets its light from the scene's own light sprites instead
const LIT = {
  'lamp-wall-r-lit': { file: file('lamp-wall-r', 0), lit: [[16, 4]], sink: 0 },
  'lantern-lit': { file: file('lantern', 0), lit: [[8, 23]], sink: 0 },
};

const bird = (name, order, { period, sink, ...bolts }) => ({
  file: file(name, 0),
  frames: order.map((frame) => file(name, frame)),
  period,
  sink,
  bolts,
});

const STARTLED = {
  'kingfisher-shy': bird('kingfisher', [0, 1, 2, 0], {
    period: 5,
    sink: 0,
    rests: 2,
    wings: 2,
    speed: 3.2,
    rise: 0.5,
  }),
  'frog-shy': { file: file('frog', 0), bolts: true, sink: 2 },
};

export const PHNOM_DA_WATER_DRESS = {
  ...Object.fromEntries(ON_SHADOW.map((name) => [name, { sink: 2 }])),
  ...Object.fromEntries(NO_SHADOW.map((name) => [name, {}])),
  ...Object.fromEntries(Object.entries(MOVING).map(moving)),
  ...LIT,
  ...STARTLED,
};

const deck = (name) => [name, { file: `decks/${name}`, walk: 0, sink: 0 }];

export const PHNOM_DA_WATER_DECKS = Object.fromEntries([deck('pdWalk64'), deck('pdOxCart')]);
