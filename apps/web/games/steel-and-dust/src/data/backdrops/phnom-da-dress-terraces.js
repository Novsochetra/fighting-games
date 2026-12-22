const VAULTS = ['landing', 'first', 'court', 'stair', 'upper', 'low', 'last'];

const vault = (name) => [`vault-${name}`, { file: `terraces/vault-${name}`, anchor: 'left' }];

const frames = (name) => [0, 1, 2, 3].map((frame) => `terraces/${name}-${frame}`);

const stirred = (name, period, look = {}) => ({
  file: `terraces/${name}-0`,
  frames: frames(name),
  period,
  ...look,
});

// what the wind has hold of: the crown over the first terrace, the roots' loose ends, the camp's cloth
const IN_THE_WIND = {
  'terrace-tree': stirred('frangipani', 22, { sink: 2 }),
  // the old one on the kerb by the hoist, its boughs over the road
  'terrace-old-tree': stirred('old-tree', 26, { anchor: 'left' }),
  'terrace-root-3': stirred('roots-3', 38),
  'terrace-camp-wall': stirred('camp-wall', 14, { anchor: 'left', sink: 2 }),
  'terrace-gate-camp': stirred('gate', 12, { sink: 2 }),
  'terrace-creeper-long': stirred('creeper-long', 24),
  'terrace-creeper-pair': stirred('creeper-pair', 28),
  'terrace-creeper-curtain': stirred('creeper-curtain', 26),
  'terrace-creeper-short': stirred('creeper-short', 22),
};

// on the masons' stage, its tail never still: up and away as a hero comes near
const WAGTAIL = {
  file: 'terraces/wagtail-0',
  frames: [0, 0, 0, 1, 2, 1, 0, 0, 1, 0, 3, 4].map((frame) => `terraces/wagtail-${frame}`),
  period: 5,
  bolts: { rests: 10, restPeriod: 8, wings: 2, speed: 2.6, rise: 0.9 },
};

// its mate on the raiders' heap, which tells of who hides behind that; its flight takes it off the screen
const MATE = [0, 1, 2, 3, 4].map((frame) => `terraces/wagtail-mate-${frame}`);

// the oil bowl under the first great vault, turning a little on its cords
const HUNG_BOWL = Array.from({ length: 8 }, (_, frame) => `terraces/hung-bowl-${frame}`);

const GECKO = ['terraces/gecko-0', 'terraces/gecko-1'];

// what the brick terraces have to themselves, drawn by `pd_zone_terraces.py`
export const PHNOM_DA_TERRACES_DRESS = {
  ...Object.fromEntries(VAULTS.map(vault)),
  'terrace-gallery': { file: 'terraces/gallery', anchor: 'left', sink: 2 },
  'terrace-shrine-wall': { file: 'terraces/shrine-wall', anchor: 'left', behind: true },
  'terrace-frame': { file: 'terraces/frame', sink: 2 },
  'terrace-tunnel': { file: 'terraces/tunnel', anchor: 'left', behind: true },
  'terrace-tunnel-brow': { file: 'terraces/tunnel-brow', anchor: 'left' },
  // the hill's tarped loot heap with its ropes tied again, on three rows of shade like every cover
  'terrace-loot-heap': { file: 'terraces/loot-heap', sink: 3 },
  'terrace-gable': { file: 'terraces/gable', anchor: 'left' },
  'terrace-knoll-roots': { file: 'terraces/knoll-roots', anchor: 'left' },
  'terrace-hearth': { file: 'terraces/hearth', anchor: 'left' },
  'terrace-pail': { file: 'terraces/pail', sink: 2 },
  // the hoist's, with its beam cut shorter so that it stands whole on the first screen
  'terrace-hoist-head': { file: 'terraces/hoist-head', sink: 6 },
  'terrace-finial': { file: 'terraces/finial', sink: 2 },
  'terrace-wreck': { file: 'terraces/wreck', anchor: 'left' },
  'terrace-gecko': {
    file: GECKO[0],
    frames: [0, 0, 0, 0, 1].map((frame) => GECKO[frame]),
    period: 50,
  },
  'terrace-wagtail': WAGTAIL,
  'terrace-wagtail-mate': { file: MATE[0], frames: [0, 1, 2, 1].map((frame) => MATE[frame]) },
  'terrace-wagtail-flight': {
    file: MATE[3],
    frames: Array.from({ length: 14 }, (_, beat) => MATE[3 + (beat % 2)]),
  },
  'terrace-hung-bowl': { file: HUNG_BOWL[0], frames: HUNG_BOWL, period: 9 },
  ...IN_THE_WIND,
};

export const PHNOM_DA_TERRACES_DECKS = {
  pdTerraceLintel: { file: 'terraces/lintel', walk: 0 },
  pdTerraceStageMid: { file: 'terraces/scaffold-mid', walk: 0 },
  pdTerraceStageLow: { file: 'terraces/scaffold-low', walk: 0 },
  pdTerraceStageHigh: { file: 'terraces/scaffold-high', walk: 0 },
};
