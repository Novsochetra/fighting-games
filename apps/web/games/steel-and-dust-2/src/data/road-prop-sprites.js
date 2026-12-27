const PK_SLAB = { frameWidth: 66, frameHeight: 92, frames: 3, anchorX: 33, anchorY: 14 };

// the jars, stakes and planks of a road beyond the lake, drawn in the same frames as the lake's own
// and set on the road by its mission's `lakeProps` (LAKE_PROP_SETS)
export const ROAD_PROP_SPRITES = {
  krBreakables: {
    file: 'koh-rong-breakables.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 8,
    anchorX: 24,
    anchorY: 29,
  },
  bokorBreakables: {
    file: 'bokor-breakables.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 8,
    anchorX: 24,
    anchorY: 29,
  },
  // Koh Ker's own: a jar, a straw-packed crate of carvings, a tied pot and a sack of stone dust
  kkBreakables: {
    file: 'kk-breakables.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 8,
    anchorX: 24,
    anchorY: 29,
  },
  // Ta Prohm's own: an offering urn, a looters' crate with a carved head, an incense bowl and a
  // cloth bundle
  tpBreakables: {
    file: 'tp-breakables.png',
    frameWidth: 48,
    frameHeight: 32,
    frames: 8,
    anchorX: 24,
    anchorY: 31,
  },
  // Phnom Da's own, whole and broken in turn: lake-hazards.js names each by its frame
  pdBreakables: {
    file: 'pd-breakables.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 36,
    anchorX: 24,
    anchorY: 29,
  },
  // a boat on its side, rice sacks, a door and bamboo stakes: whole, broken through, a low heap
  pdFence: {
    file: 'pd-fence.png',
    frameWidth: 96,
    frameHeight: 42,
    frames: 3,
    anchorX: 48,
    anchorY: 41,
  },
  kulenBreakables: {
    file: 'kulen-breakables.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 8,
    anchorX: 24,
    anchorY: 29,
  },
  kulenFence: {
    file: 'kulen-fence.png',
    frameWidth: 80,
    frameHeight: 84,
    frames: 3,
    anchorX: 40,
    anchorY: 82,
    density: 2,
  },
  kulenPlanks: {
    file: 'kulen-planks.png',
    frameWidth: 66,
    frameHeight: 87,
    frames: 3,
    anchorX: 33,
    anchorY: 8,
  },
  tpFence: {
    file: 'tp-fence.png',
    frameWidth: 36,
    frameHeight: 53,
    frames: 3,
    anchorX: 18,
    anchorY: 52,
  },
  // Preah Khan's own: jars, a palm-sugar tub, rice sacks, tool chests, mats and baskets; and from the thirtieth on
  // the painted ones of the Outer Wall, which its mission lays by their own `look`, and last the bowl of rice and the low
  // pots
  pkBreakables: {
    file: 'pk-breakables.png',
    frameWidth: 48,
    frameHeight: 30,
    frames: 48,
    anchorX: 24,
    anchorY: 29,
  },
  // the raiders' barricade at the east gate: its right end stands against the step of the gate's roof
  pkFence: {
    file: 'pk-barricade.png',
    frameWidth: 72,
    frameHeight: 46,
    frames: 3,
    anchorX: 26,
    anchorY: 45,
  },
  // their picket gate on the dike (pk_road_painted_gate.py): the line it holds runs between its two posts, and past them
  // there is room for the boards that fly off as it comes down, from its fourth frame to its last
  pkGate: {
    file: 'pk-gate.png',
    frameWidth: 150,
    frameHeight: 72,
    frames: 10,
    anchorX: 68,
    anchorY: 71,
  },
  // the middle of the rope bridge, with its rope from post to post. After the three frames every deck has, two of
  // its boards cracking
  pkPlanks: {
    file: 'pk-planks.png',
    frameWidth: 106,
    frameHeight: 87,
    frames: 5,
    anchorX: 53,
    anchorY: 24,
  },
  // and what hangs from its two ends without it: three frames whipping down, four swaying
  pkTorn: {
    file: 'pk-torn.png',
    frameWidth: 106,
    frameHeight: 62,
    frames: 7,
    anchorX: 53,
    anchorY: 24,
  },
  // a weak stretch of the galleries' roof: ribs of 16, so 32, 48 and 64 are whole stones
  pkSlab: { file: 'pk-slab.png', ...PK_SLAB },
  // of other stones, cracked in other places, for the second one on a screen
  pkSlabB: { file: 'pk-slab-b.png', ...PK_SLAB },
};
