// the pieces Ta Prohm's zones are dressed with by hand (`dress` in a zone), in
// assets/backdrops/ta-prohm/dress/ unless they name their own `file`; a lamp's `lit` spots are
// where its flame burns in the piece, lit with the scene's halo (src/render/tiles/)
const PLAIN = [
  'baluster',
  'block',
  'candle-shelf-out',
  'carved-pile',
  'chisels',
  'columns-leaning',
  'columns',
  'crates',
  'door-blocked',
  'doorframe',
  'doorway',
  'drum',
  'fern',
  'grass',
  'hoist',
  'leaf-pile',
  'lintel-pile',
  'lintel',
  'lotus-row',
  'mallet',
  'moss',
  'mushrooms',
  'naga-head',
  'naga-rail',
  'offering',
  'pebbles',
  'pediment',
  'pillar-stub',
  'pillar',
  'pot',
  'root-column',
  'root-loop',
  'rope-coil',
  'rope-tripod',
  'rubble-pediment',
  'saw',
  'shrine',
  'stele',
  'stones',
  'straw-crate',
  'stump',
  'tent',
  'urn',
  'wall-corner',
  'wedges',
  'well',
  'arch',
  'altar',
  'crate-stack',
  'hoist-roof',
  'root-arch',
  'root-hill',
  'root-low',
  'root-lotus',
  'rope-pots',
  'sledge',
  'taken-crate',
  'taken-helmet',
  'taken-lantern',
  'taken-lintel',
  'taken-saw',
  'taken-stele',
  'tree-leg-l',
  'tree-leg-r',
];

const HANGERS = ['root', 'rope', 'vine'].flatMap((kind) =>
  ['', '-104', '-128', '-152'].map((length) => `hang-${kind}${length}`),
);

const LIT = {
  'niche-lamp': [[14, 17]],
  'niche-candles': [[13, 17]],
  'bowl-sconce': [[17, 8]],
  torch: [[14, 8]],
  'hang-lantern': [[15, 26]],
  'lantern-post': [[13, 13]],
  'candle-shelf': [[17, 5]],
  brazier: [[12, 9]],
  candles: [[15, 9]],
  'stone-lantern': [[8, 19]],
  'lantern-jug': [[10, 15]],
};

// the plants and roots cut from the pictures the zones' grounds come from: the Yard's grass lies along
// its slabs, its mat over their tops and its blades above them
const GROUND_GREENERY = {
  'grass-long': { sink: 9 },
  'grass-short': { sink: 9 },
  'grass-plain': { sink: 9 },
  'roots-m': {},
  'roots-l': {},
  'tun-moss': { sink: 2 },
  'tun-mushrooms': { sink: 2 },
  'tun-fern': { sink: 2 },
  'tun-roots-m': {},
  'tun-roots-l': {},
  'roof-moss': { sink: 2 },
  'roof-fern': { sink: 2 },
  'roof-leaves': { sink: 2 },
};

const OWN_FILES = {
  // the tree on its brick plinth stands in the Yard's trench, behind the road, its plinth a ledge
  'brick-tree': { behind: true },
  // the fallen gate tower lies behind the Yard's terrace, its left edge on its spot
  gopura: { file: 'piece-gopura', anchor: 'left', behind: true },
  'gallery-wall': { file: 'gallery-wall', anchor: 'left', behind: true },
  'prop-bare': { file: 'prop-bare' },
  'lift-post-l': { file: 'lift-post-l' },
  'lift-post-r': { file: 'lift-post-r' },
  'lift-lintel': { file: 'lift-lintel' },
  // the roofless gallery far below in a gap of the Roof
  'gap-deep': { file: 'gap-deep' },
  // the root that holds a block over the Tunnels' lesson, open once it lets go, and the block
  'fx-root-fist': { file: 'fx-root-fist' },
  'fx-root-fist-open': { file: 'fx-root-fist-open' },
  'fx-block': { file: 'fx-block' },
  'fx-block-small': { file: 'fx-block-small' },
  'fx-block-level': { file: 'fx-block-level' },
  'prop-loaded': { file: 'prop-loaded' },
  'prop-fallen': { file: 'prop-fallen' },
  'prop-stone': { file: 'prop-stone' },
  // the monkeys run off when a hero comes near
  'monkey-hang': { bolts: true },
  'monkey-sit': { bolts: true },
  'monkey-sit2': { bolts: true },
  'monkey-stand': { bolts: true },
  // the stone face in the court's wall opens its amber eye while the Root Guardian is up
  face: { file: 'face', awake: 'face-lit', lit: [[11, 22]] },
};

export const TA_PROHM_DRESS = {
  ...Object.fromEntries([...PLAIN, ...HANGERS].map((name) => [name, {}])),
  ...Object.fromEntries(Object.entries(LIT).map(([name, lit]) => [name, { lit }])),
  ...GROUND_GREENERY,
  ...OWN_FILES,
};
