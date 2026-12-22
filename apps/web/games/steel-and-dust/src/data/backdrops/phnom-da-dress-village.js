import { VILLAGE_LIFE } from './phnom-da-dress-village-life.js';

const own = (name, rest = {}) => [name, { file: `dress/village/${name}`, ...rest }];

const FLOORS = ['floor-cane-32', 'floor-cane-48', 'floor-old-48', 'floor-old-64'];
const POSTS = [
  'landing-piles',
  'step-block',
  'step-stump',
  'step-fork',
  'step-sill',
  'stair-48',
  'tie-cord',
  'tie-wrap',
  'tie-cross',
  'tie-hoop',
  'tie-knot',
  'post-32',
  'post-48',
  'post-56',
  'post-64',
  'post-80',
  'post-weed-a',
  'post-weed-b',
  'trunk-64-a',
  'trunk-64-b',
  'bundle-48',
  'bundle-80',
];
const HUNG = [
  'chillies',
  'fish-trap-hung',
  'net-coil',
  'net-swag',
  'hammock',
  'lantern-hung',
  'lamp-bowl',
];

const LIFT_NET = [0, 1, 2, 1].map((frame) => `dress/village/lift-net-${frame}`);

// what the stilt village has to itself, drawn by `pd_zone_village.py`
export const PHNOM_DA_VILLAGE_DRESS = Object.fromEntries([
  own('long-wall', { behind: true }),
  own('headman', { behind: true }),
  own('shed-back', { behind: true }),
  own('brace-48', { behind: true }),
  own('strut-l', { behind: true, anchor: 'left' }),
  own('strut-r', { behind: true, anchor: 'left' }),
  own('goods', {
    sink: 2,
    lit: [
      [59, 22],
      [22, 17],
    ],
  }),
  own('fish-rack'),
  own('rail-32'),
  own('lamp-post', { lit: [[8, 28]] }),
  own('crane'),
  own('tray', { sink: 1 }),
  own('cast-net'),
  own('spirit-pile', { behind: true }),
  own('mooring'),
  own('hide-jars-wet', { sink: 2 }),
  own('low-table', { sink: 2 }),
  own('spilt-baskets', { sink: 2 }),
  // before the washing, which moves and so is drawn after all that is still
  own('barricade', { sink: 2, live: true }),
  own('loot-boat'),
  own('torn-ends', { behind: true }),
  own('gangplank'),
  own('gutter-deck'),
  own('gutter-eave'),
  own('lit-beam'),
  own('lantern-bracket', { lit: [[6, 18]] }),
  own('lantern-rod', { sink: 2, lit: [[31, 31]] }),
  ...[...FLOORS, ...POSTS].map((name) => own(name, { anchor: 'left' })),
  ...HUNG.map((name) => own(name)),
  ...VILLAGE_LIFE,
  ['lift-net', { file: LIFT_NET[0], frames: LIFT_NET, period: 26, lit: [[14, 75]] }],
]);

const deck = (name, { walk = 0, sink = 0 } = {}) => [name, { file: `decks/${name}`, walk, sink }];

export const PHNOM_DA_VILLAGE_DECKS = Object.fromEntries([
  // its crossed ridge ends stand up over the row that is walked on
  deck('pdLongRoof', { walk: 9 }),
  // the rolled mat lies on the boards
  deck('pdAwning80', { walk: 5 }),
  deck('pdDuckHouse'),
  deck('pdBambooRaft', { sink: 1 }),
  deck('pdWalkwayEnd'),
  deck('pdHoistStage'),
]);
