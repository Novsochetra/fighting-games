// the sheets a road's jars, stakes, planks and kegs are drawn from: the lake's, or a road's own in the
// same frames, named by its mission's `lakeProps`; `looks` are other planks and fences than its own,
// which a falling stretch or a fence asks for by name (a gallery's roof slab beside a rope bridge, a
// picket gate beside a barricade); `wholes` are the frames a kind takes in turn along the road while
// it is whole, so that fifteen jars are not one jar (a pair is one that breaks in a way of its own);
// `crate` is the crate a road's rations come in, whole and broken, and `lowCrate` the low bowl a zone
// asks for (`crateLow`); `stones` are the looks of planks that are of stone: they crack and break up
// (`render/scene/breaking/`), where boards blink red and drop; `torn` hangs from the ends of a bridge
// whose boards have dropped; `falls` names the looks of fences that come down frame by frame, with the
// ticks each frame is held (`held`) and the first of them (`down`, after one for each blow before): any
// other fence is down at once; `stores` is a second sheet of breakables that every other one of a kind
// is drawn from; `boulder` is a road's own rolling stone
export const LAKE_PROP_SETS = {
  lake: { breakables: 'breakables', fence: 'fence', planks: 'planks' },
  tonleSap: { breakables: 'pbBreakables', fence: 'fence', planks: 'planks', crate: [8, 9] },
  kulen: {
    ...{ breakables: 'kulenBreakables', fence: 'kulenFence', planks: 'kulenPlanks' },
    crate: [4, 5],
    wholes: { basket: [[0, 1]], jar: [[2, 3]], crate: [[4, 5]] },
  },
  kohKer: { breakables: 'kkBreakables', fence: 'fence', planks: 'planks' },
  bokor: { breakables: 'bokorBreakables', fence: 'kulenFence', planks: 'kulenPlanks' },
  kohRong: { breakables: 'krBreakables', fence: 'fence', planks: 'planks' },
  taProhm: { breakables: 'tpBreakables', fence: 'tpFence', planks: 'planks' },
  phnomDa: { breakables: 'pdBreakables', fence: 'pdFence', planks: 'pdBridge' },
  sambor: { breakables: 'spBreakables', fence: 'spFence', planks: 'spPlanks' },
  bengMealea: {
    breakables: 'bmBreakables',
    stores: 'bmStores',
    fence: 'bmThornFence',
    planks: 'bmOldSpan',
  },
  neakPean: { breakables: 'npBreakables', fence: 'npFence', planks: 'npPlanks' },
  banteayChhmar: {
    ...{ breakables: 'bcBreakables', fence: 'bcFence', planks: 'bcPlanks' },
    looks: { boards: 'bcBridgeBoards' },
    crate: [8, 9],
    lowCrate: [10, 11],
  },
  preahKhan: {
    ...{ breakables: 'pkBreakables', fence: 'pkFence', planks: 'pkPlanks', keg: 'pkKeg' },
    looks: { slab: 'pkSlab', slabB: 'pkSlabB', gate: 'pkGate' },
    falls: { gate: { held: 3, down: 3 } },
    ...{ stones: ['slab', 'slabB'], cracks: [1, 3, 4], torn: 'pkTorn' },
    // a crate with a brace across is always the food, and so is a low bowl; what else is packed in wood is a tool chest
    crate: [16, 17],
    lowCrate: [44, 45],
    wholes: {
      jar: [0, [8, 24], [12, 27], [9, 26], [10, 25], [14, 15], [13, 28], [11, 26]],
      crate: [[18, 19]],
      sack: [6, [20, 21]],
      basket: [4, [22, 23], 4, [22, 23], [22, 23]],
    },
  },
  phnomBanan: {
    ...{ breakables: 'pbBreakables', fence: 'pbBarricade', planks: 'pbPlanks' },
    looks: { cliff: 'pbCliffPlanks', span: 'pbSpan' },
    crate: [8, 9],
    ...{ cracks: [1, 1, 1], boulder: 'pbBoulder', keg: 'pbKeg' },
  },
};
