export const TONLE_SAP_KITS = [
  // the village's old bank: sunlit slabs on red earth
  {
    name: 'ts-bank',
    autotile: true,
    strip: true,
    fringe: true,
    mat: true,
    corners: true,
    depthShade: 1,
    depthMax: 0.3,
    shade: 'tsBank',
    backTone: 'tsBankBack',
    backShade: 0.42,
    hollow: 4,
  },
  // the drowned forest's banks: grey slabs on dark roots
  {
    name: 'ts-forest',
    autotile: true,
    strip: true,
    fringe: true,
    mat: true,
    corners: true,
    depthShade: 1,
    depthMax: 0.3,
    shade: 'tsForest',
    backTone: 'tsForestBack',
    backShade: 0.42,
    hollow: 4,
  },
  // the ship that fell into the lake: pale plates on dark machine
  {
    name: 'ts-hull',
    autotile: true,
    strip: true,
    fringe: true,
    mat: true,
    corners: true,
    depthShade: 1,
    depthMax: 0.3,
    shade: 'tsHull',
    backTone: 'tsHullBack',
    backShade: 0.42,
    hollow: 4,
  },
  // the same plates out in the grey of the storm, in the colours of the dock and the ledges they join
  {
    name: 'ts-hull-pool',
    autotile: true,
    strip: true,
    fringe: true,
    mat: true,
    corners: true,
    depthShade: 1,
    depthMax: 0.3,
    shade: 'tsHullPool',
    backTone: 'tsHullPoolBack',
    backShade: 0.42,
    hollow: 4,
  },
];

// what stands on the bank has its feet a row into the slabs, and what grows out of the water stands
// where it is told
const ON_THE_BANK = ['reeds', 'jar-small', 'jar', 'hen', 'lantern', 'egret', 'rack', 'basket'];
const ON_THE_ROOTS = ['fern', 'fern-turned', 'mushrooms'];
const ON_THE_HULL = [
  'ring',
  'mushrooms',
  'rib-steps-turned',
  'root',
  'pod',
  'cables-long',
  'cables-short',
  'bat-1',
  'bat-2',
  'machine',
  'crab',
  'rib-stump',
].map((name) => `wreck-${name}`);
const ON_THE_DOCK = ['heap', 'reeds', 'reeds-low', 'ledge-left'].map((name) => `pool-${name}`);
const IN_THE_WATER = ['reeds-low', 'reeds-low-turned'];

const named = (names, options) =>
  Object.fromEntries(names.map((name) => [`ts-${name}`, { ...options }]));

export const TONLE_SAP_DRESS = {
  ...named([...ON_THE_BANK, ...ON_THE_ROOTS, ...ON_THE_HULL, ...ON_THE_DOCK], { sink: 1 }),
  // the hull has settled into the bank it fell on
  'ts-hull': { sink: 2 },
  ...named(['forest-tree', 'forest-knee', 'chase-knee'], {}),
  ...named(IN_THE_WATER, {}),
};
