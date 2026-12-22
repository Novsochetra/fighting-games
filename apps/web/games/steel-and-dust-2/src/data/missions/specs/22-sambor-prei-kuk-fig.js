import { archOf } from '../hollow-shapes.js';
import { FIG_DRESS } from './22-sambor-prei-kuk-fig-dress.js';
import { figLights } from './22-sambor-prei-kuk-fig-lights.js';
import { colsFrom, deck, groundOf, ledge, masses, roof } from './22-sambor-prei-kuk-kit.js';
import { cover, hide } from './22-sambor-prei-kuk-tells.js';

const col = colsFrom(4);

const GROUND = [
  // the road in from the ravine: over a crag of its rim, down past the great fig, and a sunk stretch
  [-19, 72],
  [-18, 80],
  [-12, 72],
  [-5, 64],
  [-4, 56],
  [-1, 64],
  // the undercroft, and a heap of its fallen floor under the gap
  [6, -16],
  [11, 0],
  [12, 8],
  [14, -16],
  // the rubble pit the undercroft opens into, and the steps up out of it to the fig tower
  [18, 0],
  [23, 24],
  [24, 48],
  // the split the gate pier falls across: a seep at its foot, a shelf of fallen brick past it
  [34, 16],
  [36, -16],
  [38, 0],
  [40, 8],
  [41, 24],
  [42, 48],
  [54, 32],
  [56, 16],
  // the enclosure wall that closes the way
  [68, 96],
];

// vaults of the old floor go on under the walk, the fig not yet in them, and give at the end
const vault = (from, to, spring = 8) =>
  archOf(col(from), col(to), { spring, crown: 24, floor: -16 });

const HOLLOWS = [
  ...vault(25, 28),
  ...vault(29, 33),
  ...vault(43, 47),
  ...vault(48, 53),
  ...archOf(col(59), col(66), { spring: -16, crown: 8, floor: -40 }),
];

const CREST = { cap: true };

export const FIG_RUIN = {
  label: 'Fig Ruin',
  scene: 'fig',
  screens: 3,
  tiles: 'sp-fig',
  ground: groundOf(col, GROUND, { end: 1152 }),
  shallows: [[col(25), col(38)]],
  hollows: HOLLOWS,
  platforms: [
    roof(col, [6, 11], 64),
    roof(col, [13, 18], 64),
    // a slab of the upper floor the fig's roots have heaved up on an arch of their own
    ledge(col, [13, 16], 104, { roof: true }),
    deck(col, [18, 24], 64, { kind: 'spRootBridge96', roof: true }),
    // a lump of the tower's plinth a root still holds up
    roof(col, [25, 29], 88, { depth: 8 }),
    // the diggers' stage, boards in the forks of two roots, against the stump of a tower they strip
    deck(col, [45, 49], 96, { kind: 'spRootStage64', roof: true }),
    // the enclosure's wall-walk, broken off but for its last length against the end wall
    roof(col, [64, 68], 64, { depth: 8 }),
  ],
  // the undercroft's roof, thick and broken at both ends of its gap, its corbels over the piers: a
  // ceiling to whoever jumps under it
  blocks: masses(col, [
    [6, 11, 48, 32, { solid: true }],
    [8, 11, 32, 24, { solid: true }],
    [13, 18, 48, 40, { solid: true }],
    [14, 17, 40, 24, { solid: true }],
    [64, 68, 64, 48],
  ]),
  lights: figLights(HOLLOWS),
  backs: masses(col, [
    // whole down to the floor: only their crests are broken, each stretch fallen lower or less than the next
    [6, 12, 40, -16, null, CREST],
    [12, 16, 32, -16, null, CREST],
    [16, 18, 48, -16],
    [18, 19, 48, -16, null, CREST],
    [19, 24, 40, -16, null, CREST],
    [25, 33, 32, -16],
    [34, 36, 40, -16, null, CREST],
    [36, 37, 48, -16, null, CREST],
    [37, 39, 56, -16, null, CREST],
    [39, 40, 48, -16, null, CREST],
    [40, 42, 40, -16, null, CREST],
    [43, 53, 32, -16],
    [56, 68, 80, -40, null, CREST],
  ]),
  topples: [
    {
      at: col(34),
      top: 48,
      length: 128,
      look: 'pier',
      give: 44,
      deck: 'spPierBridge',
      shores: [{ at: col(35.1) }],
    },
  ],
  covers: [cover(col(9), 'rootmass', 'top'), cover(col(31), 'pinnacle'), cover(col(50.5), 'spoil')],
  dress: FIG_DRESS,
  // what the raiders left lying: each beside its own camp, stash or offering
  breakables: [
    [col(14.9), 'basket'],
    [col(18.9), 'pot'],
    [col(47.3), 'crate'],
  ],
  rootStrikes: [
    { at: col(8), every: 240, first: 200, wave: 0 },
    { at: col(26.5), every: 280, first: 160, wave: 2 },
    { at: col(44.5), every: 260, first: 120 },
    { at: col(52.5), every: 260, first: 250 },
  ].map((strike) => ({ ...strike, sprite: 'spRootStrike' })),
  waves: [
    { ...hide(['assassin', 'knife', 'grunt'], col(9)), at: col(4) },
    // a macaque sits by the figs they have heaped on the slab, and more come down to it
    {
      kinds: ['macaque', 'figMonkey', 'sling'],
      at: col(16),
      standing: [['figMonkey', col(13.6)]],
    },
    {
      ...hide(['knife', 'shield', 'bomber', 'assassin'], col(31)),
      at: col(26),
      standing: [['sling', col(27)]],
    },
    { ...hide(['knife', 'shorer', 'hodman', 'hauler'], col(50.5)), at: col(46) },
  ],
  exit: {
    kind: 'fall',
    at: col(60),
    width: 80,
    ride: 160,
    brace: 48,
    midFloor: 120,
    arriveAt: 8,
    art: 'figFall',
    standAboard: true,
  },
};
