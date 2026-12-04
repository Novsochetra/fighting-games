// the pieces Preah Vihear's zones are set with by hand (`dress` in a zone), in
// assets/backdrops/preah-vihear/dress/: the set pieces that stand behind the fighters (cut by
// concepts/stages/preah-vihear/scripts/pieces.py) and the kit's small dressing (dressing.py)
const SET_PIECES = [
  ...[48, 56, 64, 72, 80, 88].map((tall) => `cause-pier-${tall}`),
  'cause-drain',
  'stem-slab',
  'stem-depot',
  'stem-stack',
  ...[48, 56, 64, 72, 80].map((tall) => `stairs-buttress-${tall}`),
  'stairs-rosette',
  'stairs-lotus',
  'stairs-niche',
  'stairs-roots',
  'stairs-tuft',
  'stairs-drift',
  'naga-rail',
  'naga-stub',
  'naga-end-left',
  'naga-end-right',
  'kite-high',
  'kite-wide',
  'kite-small',
  'altar',
  'boulders-pair',
  'brazier-bowl',
  'cache',
  'cart',
  'causeway-frangipani',
  'cold-fire',
  'dead-tree',
  'edge-boulder',
  'edge-gable',
  'edge-tree',
  'edge-winch',
  'fire-ring',
  'frangipani',
  'gable',
  'gallows',
  'gate-great',
  'gate-open',
  'gong',
  'gong-struck',
  'kite-rack',
  'kite-winch',
  'kite-wreck',
  'lantern-post',
  'lion',
  'lotus-post',
  'naga-end-small',
  'naga-left',
  'naga-right',
  'rim-eggs',
  'rim-frangipani',
  'sanctuary',
  'scaffold-foot',
  'shrine',
  'signal-post',
  'signal-post-lit',
  'slab',
  'spirit-house',
  'supply',
  'tent',
  'termite',
  'trailhead',
  'tray',
  'weapon-rack',
  'winch',
  'winch-broken',
  'wreck-cart',
  'wreck-crane',
];

const numbered = (name, count, skip = []) =>
  Array.from({ length: count }, (_, i) => i)
    .filter((i) => !skip.includes(i))
    .map((i) => `${name}-${i}`);

// the hide stretched on a frame (cache 3) reads as a blank sign, so it is never cut
const DRESSING = [
  ...numbered('foot', 10),
  ...numbered('edge', 10),
  ...numbered('shrub', 4),
  ...numbered('rubble', 9),
  ...numbered('brazier', 7),
  ...numbered('cache', 9, [3]),
  ...numbered('offering', 7),
  ...numbered('arch', 3),
];

const animated = (names, period) => ({
  file: `dress/${names[0]}`,
  frames: names.map((name) => `dress/${name}`),
  period,
});

const PLACED = {
  // hung below an arriving zone's screen, seen only from the ride below it
  'rim-skirt': { anchor: 'left' },
  'shelf-skirt': { anchor: 'left' },
  'rim-rock-rise': { anchor: 'left' },
  // tufts that sway at the cliff's foot, bend on the stairs and whip in the high wind (flat in a
  // gust), and the saffron cloth on its post
  'grass-still': animated(['grass-0', 'grass-1'], 40),
  'grass-breeze': animated(['grass-0', 'grass-3', 'grass-2', 'grass-3'], 16),
  'grass-wind': { ...animated(['grass-2', 'grass-3', 'grass-3', 'grass-flat'], 7), wind: true },
  'grass-edge': {
    ...animated(['grass-dark-2', 'grass-dark-3', 'grass-dark-3', 'grass-dark-flat'], 7),
    wind: true,
  },
  // the hawk on its wingbeats, high over the Cliff Foot and low in the updraft past the lip
  'hawk-high': animated(['hawk-high-0', 'hawk-high-1', 'hawk-high-3', 'hawk-high-1'], 12),
  'hawk-low': animated(['hawk-low-0', 'hawk-low-1', 'hawk-low-3', 'hawk-low-1'], 14),
  'rim-frangipani-sway': animated(
    ['rim-frangipani-0', 'rim-frangipani-1', 'rim-frangipani-2', 'rim-frangipani-1'],
    30,
  ),
  cloth: animated(['cloth-post-0', 'cloth-post-1', 'cloth-post-2', 'cloth-post-3'], 9),
  'scaffold-wall': { anchor: 'left', behind: true },
  'scaffold-frame-left': { file: 'shaft-tower-left' },
  'scaffold-frame-right': { file: 'shaft-tower-right' },
  'stairs-niche': { lit: [[12, 13]] },
  // the dock's own plank deck is the walk line it stands on, and the cliff's rim and the scaffold's
  // head (the two rides' top stations, beside the shafts) sink to their grass line and paving
  dock: { sink: 14 },
  'cliff-rim': { file: 'cliff-rim', sink: 57 },
  'scaffold-head': { file: 'scaffold-head', sink: 8 },
  'cliff-wall': { file: 'dock-wall', anchor: 'left' },
};

export const PREAH_VIHEAR_DRESS = {
  ...Object.fromEntries([...SET_PIECES, ...DRESSING].map((name) => [name, {}])),
  ...PLACED,
};

// the decks a fighter stands on that are not stone, drawn from their pictures in decks/ (cut by
// causeway_pieces.py) with the row their planks are walked on; a hung deck gives a little underfoot
const deck = (walk, sink = 0) => ({ walk, sink });

export const PREAH_VIHEAR_DECKS = Object.fromEntries(
  Object.entries({
    pvTrestle: deck(1),
    pvHangDeck: deck(28, 2),
    pvHangDeckStairs: deck(72, 2),
    pvBridgeLeft: deck(21, 1),
    pvBridgeRight: deck(21, 1),
  }).map(([name, place]) => [name, { file: `decks/${name}`, ...place }]),
);
