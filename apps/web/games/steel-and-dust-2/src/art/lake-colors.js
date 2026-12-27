export const LAKE_COLORS = {
  clay: '#9a4e26',
  clayDark: '#4e2410',
  stone: '#8a8a7b',
  stoneDark: '#4a4e4b',
  wicker: '#a8783c',
  stake: '#7a5230',
  stakeDark: '#3a2414',
  // the pale unbarked timber of a picket gate
  picket: '#c2a26c',
  picketDark: '#776750',
  plank: '#8a6a44',
  bombShadow: '#05070d',
  smoke: '#3a3a44',
  foam: '#d8eef4',
  // a ferry's rope: its lit strands, its body, both of them where it is wet, the shade under it
  ropeLight: '#d6be90',
  rope: '#86684a',
  ropeWetLight: '#8f7753',
  ropeWet: '#54402f',
  ropeEdge: '#2c2628',
};

// what wading leaves on a green pool: its foam, the lines of a ring near and far, its likeness, the sun on it
export const WADE_COLORS = {
  foam: '#e9edd3',
  pale: '#b3c4a8',
  ring: '#86a08e',
  // the cup a stone throws up: its torn rim and its side
  crest: '#e9edd3',
  cup: '#b3c4a8',
  likeness: '#35504f',
  gold: '#eacb84',
};

// what a raft hauled over the last temple's moat leaves on it: the evening's own copper
export const RAFT_COLORS = { foam: '#d8a873', pale: '#a4714a', ring: '#5c4a3c', gold: '#e2a45c' };

// what falls out of boards that give way: their dust, and splinters of them
export const WOOD_BREAK_COLORS = {
  grit: ['#fbe3ad', '#8a5a34', '#a8683c'],
  chip: ['#e6b25e', '#a8683c', '#5b3a26'],
};

// a stretch of old roof that gives way: its cracks and their sunlit lip, the grit out of its joints, the chips off it
export const STONE_BREAK_COLORS = {
  crack: '#1c110c',
  gather: '#2c1d15',
  lip: '#936a47',
  grit: ['#936a47', '#72523a', '#be8f59'],
  chip: ['#be8f59', '#936a47', '#72523a'],
};

// a ferry's rope in inks of its own (its `rope`'s `inks` in data/boats.js), and the scrap of red cloth tied on
// one; the evening's edge is no darker than the joints of the bridge behind it
export const ROPE_INKS = {
  moat: {
    light: '#e5c480',
    body: '#946f3f',
    edge: '#664a2e',
    rag: ['#f36d3d', '#d63e28', '#a2271f'],
    drip: '#fbe9a4',
  },
  evening: { light: '#a4714a', body: '#6f4e38', edge: '#46332a' },
};
