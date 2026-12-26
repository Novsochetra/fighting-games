// what lies and swims under the clear water of each scene, by the scene's name; a zone adds things of its
// own in its spec's `flood: { drowned: {...} }`, written the same way. x are offsets from the zone's
// left wall, rows the screen's (its foot is 216)
//
// `floor`: a painted bed of sand and stones, the sand's top 15 rows under `row`, in `spans` [from, to].
// Least stone lies at its multiples of 128, so end a span there; one that goes by at a gallop ends anywhere in
// its painting, so it `fades` over its first and its last px
// `things`: [x, piece of dressing, the row its foot is on, 'behind' for one past the piers], two or three
// to a screen; over the floor's own stones they are a tangle, so they lie at its bare sand, the multiples of
// 512 and up to 60 past them, and 330 to 370 and 405 to 435 past them
// `shoals`: { x: [from, to], y, count, shape, ticks, within: [from, to], aboard }, a loose handful of silver fish,
// three or four at most, in one of the shapes of shoal-places.js: no two in one screen in the same. They flee a
// wader, their middle never out of `within`; `aboard`, they race the raft and count x from its stern; `shows`, how much of them
// is seen over the water's tint too, or it eats up their dark backs
// `drifts`: how much of a gallop's speed the floor goes by with, its things coming round each `loop`
const LAKE = 198;
const FOOT = 219;

const EDGE = {
  floor: { row: LAKE, spans: [[-128, 1280]] },
  things: [
    [246, 'np-weed-a', 212],
    [340, 'np-stems-low', 217],
    [540, 'np-sunk-finial', FOOT],
    // over the end of the floor's own fallen lintel
    [638, 'np-weed-b', 217],
    [860, 'np-sunk-jar', FOOT],
    // what fell out of the stilt walk, under its gap
    [1056, 'ed-boards', 214],
    [1094, 'np-weed-b', 217],
  ],
  shoals: [
    { x: [160, 236], y: 203, count: 3, shape: 1, ticks: 620 },
    { x: [530, 630], y: 204, count: 4, ticks: 700, start: 200 },
    { x: [1010, 1110], y: 205, count: 3, shape: 2, ticks: 560, start: 90 },
  ],
};

const GALLOP = {
  drifts: 1,
  loop: 1024,
  // it goes under at the foot of the far bank
  floor: { row: LAKE, spans: [[-128, 1408]], fades: 64 },
  things: [
    [60, 'np-sunk-lintel', FOOT],
    [87, 'np-weed-b', 218],
    [350, 'np-sunk-trunk', FOOT],
    [548, 'np-sunk-blocks', FOOT],
    [640, 'np-weed-b', 217],
    [862, 'np-sunk-drum-tipped', FOOT + 9],
    [878, 'np-weed-a', 218],
    [934, 'np-stems-low', 217],
  ],
  // the first races in the raft's own wake, clear of the horse's picture in the water
  shoals: [
    { x: [-54, -26], y: 203, count: 4, ticks: 460, aboard: true },
    { x: [222, 262], y: 204, count: 3, shape: 1, ticks: 520, start: 170, aboard: true },
  ],
};

const CAUSEWAY = {
  // none before the landing's own bank, and none so far west that it comes in with the zone's water in
  // the middle of the picture; the last span lies under the sunken walk of the stepping pillars
  floor: { row: LAKE, spans: [[0, 512]] },
  things: [
    [-112, 'np-sunk-blocks', FOOT],
    [-84, 'np-stems-low', 217],
    // where the floor begins
    [-6, 'np-sunk-trunk', FOOT + 4],
    [38, 'np-weed-a', 213],
    [246, 'np-bubbles', 211],
    [350, 'np-weed-c', 217],
    [574, 'np-weed-c', 217],
    [648, 'np-bubbles', 212],
    [988, 'np-bubbles', 214],
    [1040, 'np-weed-c', 217],
  ],
  // none under the quay, where the fallen lintel lies
  shoals: [
    { x: [-120, -20], y: 203, count: 3, shape: 1, ticks: 640 },
    { x: [592, 650], y: 194, count: 3, shape: 2, ticks: 600, start: 120, shows: 0.4 },
    { x: [950, 1026], y: 189, count: 4, ticks: 720, start: 60, shows: 0.4 },
  ],
};

const POOLS = {
  floor: { row: LAKE, spans: [[-128, 1152]] },
  things: [
    // where the causeway's deeper water ends beside the lake
    [-150, 'np-sunk-blocks', FOOT],
    [30, 'np-weed-b', 217],
    [420, 'np-sunk-drum', FOOT],
    [558, 'np-sunk-jar', FOOT],
    [870, 'np-sunk-lintel', FOOT],
    [1044, 'np-weed-a', 213],
    // on the beds of the two full pools
    [222, 'np-weed-a', 184],
    [342, 'np-bubbles', 181],
    [766, 'np-bubbles', 181],
    [872, 'np-weed-b', 184],
  ],
  shoals: [
    { x: [226, 300], y: 149, count: 3, shape: 1, ticks: 580, within: [218, 322], shows: 0.5 },
    {
      x: [772, 880],
      y: 158,
      count: 3,
      shape: 2,
      ticks: 700,
      start: 130,
      within: [750, 885],
      shows: 0.5,
    },
    { x: [380, 480], y: 203, count: 3, ticks: 620, shows: 0.4 },
  ],
};

const CONDUIT = {
  // pale stones for what has fallen into the old drain to stand on
  floor: { row: 204, spans: [[-128, 1280]] },
  things: [
    [1046, 'np-weed-c', 218],
    [1094, 'np-bubbles', 214],
  ],
  shoals: [
    { x: [170, 236], y: 203, count: 3, shape: 1, ticks: 640 },
    { x: [1042, 1104], y: 202, count: 3, shape: 2, ticks: 700, start: 80 },
  ],
};

const ISLAND = {
  things: [
    [34, 'np-weed-c', 217],
    [66, 'np-bubbles', 205],
    [156, 'np-weed-b', 217],
    [334, 'np-bubbles', 208],
  ],
  // a few in the tree's arch only, out of the False Naga's way, and they keep to it
  shoals: [{ x: [54, 62], y: 188, count: 3, shape: 2, ticks: 480 }],
};

export const NEAK_PEAN_DROWNED = {
  edge: EDGE,
  gallop: GALLOP,
  causeway: CAUSEWAY,
  pools: POOLS,
  conduit: CONDUIT,
  island: ISLAND,
};
