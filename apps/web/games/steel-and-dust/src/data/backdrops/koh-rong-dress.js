const numbered = (zone, count) => Array.from({ length: count }, (_, i) => `${zone}-${i}`);

// every piece but the beach's own sand-footed finds carries a soft shadow in two rows under its
// foot, so it is set two rows down onto the tile
const SHADOWED = { sink: 2 };

const animated = (names, period) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
});

const COVERS = [
  'hide-boat',
  'hide-hut',
  'hide-boulder',
  'hide-traps',
  'hide-sail',
  'hide-jars',
  'hide-crates',
  'hide-barrels',
  'hide-shed',
  'hide-fig',
  'hide-leanto',
  'hide-banana',
  'hide-casks',
  'hide-cargo',
];

const SET_PIECES = [
  'set-house',
  'set-squid-rack',
  'set-davits',
  'set-net-bench',
  'set-float-frame',
  'set-crane',
  'set-lighthouse',
  'set-palms',
  'set-young-palms',
  'set-gate',
  'set-hatch',
  'set-awning',
  'set-crates',
  'set-hoist-head',
  'set-lamplift-head',
];

const TELLS = {
  'crab-tell': animated(['crab-0', 'crab-1'], 6),
  'crab-run': animated(['crab-1', 'crab-0'], 4),
  // the pier's pale ghost crab, which reads on the tarred barrels
  'crabpale-tell': animated(['crabpale-0', 'crabpale-1'], 6),
  'crabpale-run': animated(['crabpale-1', 'crabpale-0'], 4),
  'gull-tell': animated(['gull-0', 'gull-1'], 6),
  'gull-flight': animated(['gull-2', 'gull-3', 'gull-2', 'gull-3'], 5),
  'firefly-tell': animated(['firefly-0', 'firefly-1'], 6),
  'firefly-burst': animated(['firefly-2', 'firefly-3'], 5),
};

const LIT = {
  'village-4': [[9, 3]],
  'village-5': [[9, 3]],
  'village-6': [[12, 6]],
  'village-7': [[12, 1]],
  'village-8': [[12, 1]],
  'pier-10': [[14, 11]],
  'hill-17': [[8, 7]],
  'hill-21': [[9, 8]],
};

const shadowed = (names) =>
  names.map((name) => [name, { ...SHADOWED, ...(LIT[name] && { lit: LIT[name] }) }]);

export const KOH_RONG_DRESS = {
  'ramp-up': { anchor: 'left' },
  'ramp-down': { anchor: 'left' },
  'ramp-down-24': { anchor: 'left' },
  'ramp-up-32': { anchor: 'left' },
  'shaft-mouth': { anchor: 'left' },
  // hung under the hill's first screen, as only the hoist sees under it as the hill comes down
  'skirt-cliff-a': { file: 'dress/skirt-a', anchor: 'left', behind: true },
  'skirt-cliff-b': { file: 'dress/skirt-b', anchor: 'left', behind: true },
  'skirt-cliff-c': { file: 'dress/skirt-c', anchor: 'left', behind: true },
  ...Object.fromEntries(numbered('beach', 25).map((name) => [name, {}])),
  ...Object.fromEntries(
    shadowed([
      ...numbered('village', 9),
      ...numbered('pier', 23),
      ...numbered('hill', 26),
      ...COVERS,
      ...SET_PIECES,
    ]),
  ),
  ...Object.fromEntries(
    ['hut', 'sail', 'crates'].map((cover) => [
      `hide-${cover}`,
      { ...SHADOWED, awake: `dress/hide-${cover}-bare`, wakes: 'sprung' },
    ]),
  ),
  ...TELLS,
  // the stern castle's own deck lies 14 rows under its rail's top, on the stern deck (+16); its
  // hull runs on under the waterline. The quay's kerb is flush with the deck it stands over
  'ship-stern': { sink: 35 },
  'ship-quay': { sink: 34 },
  'ship-bow': { sink: 34 },
  'ship-rail': {},
  'ship-mast-main': {},
  'ship-mast-fore': {},
  // the boulder steps' granite: each flat top a row over its step's walk line, its foot in the sand
  'beach-rock-pair': { sink: 71 },
  'beach-rock-tall': { sink: 95 },
  // the bow's curved end, in front of the hull's planks, its main deck line on the main deck (+16)
  'ship-bow-hull': { sink: 12 },
  // a frame timber over each joint where the hull's deck steps down, its top just over the lower deck
  'ship-rib': { sink: 32 },
  'cargo-boom': { anchor: 'left' },
  'set-join-tree': {},
  'set-join-house': {},
  // the gully's pools: their water 1 row under the sand, their wet rocks standing out of it
  tidepool: { sink: 13 },
  'tidepool-crab': { sink: 13 },
  'gully-slope': { anchor: 'left', sink: 1 },
  'gully-slope-r': { anchor: 'left', sink: 1 },
  'slab-prop': { sink: 1 },
  'gully-bank': { anchor: 'left', behind: true },
  'dune-slope': { anchor: 'left', sink: 1 },
  'sand-end': { anchor: 'left', sink: 47 },
  // behind the punts at the first join, so both show their whole hulls (round 9, row 3)
  'sea-rocks': { sink: 8, behind: true },
  'roof-post': { behind: true, sink: 1 },
  'ledge-pillar': { behind: true, sink: 1 },
  'wall-niche': { behind: true, lit: [[10, 17]] },
  'sky-spar': {},
  'crab-scuttle': animated(['crab-0', 'crab-1'], 9),
  'crab-pause': animated(['crab-0', 'crab-0', 'crab-0', 'crab-1'], 30),
  waterfall: animated(['waterfall-0', 'waterfall-1', 'waterfall-2', 'waterfall-3'], 5),
  ...Object.fromEntries(
    ['mat', 'traps', 'sail', 'tarp', 'barrel', 'frame', 'leaves', 'sand'].map((part) => [
      `sprung-${part}`,
      {},
    ]),
  ),
};

// a hung deck gives a little underfoot, its ropes or chains running 110 rows up off the screen;
// the boat's deck is its gunwale, its cabin roof 18 over it
const deck = (walk, sink = 0) => ({ walk, sink });

export const KOH_RONG_DECKS = Object.fromEntries(
  Object.entries({
    krHangDeck32: deck(134, 1),
    krHangDeck48: deck(144, 1),
    krPunt: deck(0, 2),
    krTrestle: deck(0),
    krPallet: deck(133, 1),
    krCrate16: deck(0),
    krSlab48: deck(6),
    krSlab32: deck(10),
    krCrate32: deck(0),
    krRopeBridge: deck(25, 2),
    krBoat: deck(66, 1),
    krSpar: deck(121, 1),
  }).map(([name, place]) => [name, { file: `decks/${name}`, ...place }]),
);
