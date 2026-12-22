import { TUNNEL_LIGHTS } from './15-ta-prohm-tunnel-lights.js';

// Ta Prohm's Root Tunnels, the galleries under the temple: a hush where the heroes land, a wall too
// high until a block falls from the roots and becomes its step, a fight on the upper gallery, a
// low squeeze under falling stone, a hall open overhead, then amber down the passage to the lift
export const ROOT_TUNNELS = {
  label: 'Root Tunnels',
  scene: 'tunnels',
  screens: 3,
  tiles: 'tpTunnel',
  ground: [
    [-300, 216],
    [0, 216],
    [0, 0],
    [224, 0],
    [224, 64],
    [544, 64],
    [544, 16],
    [752, 16],
    [752, 8],
    [768, 8],
    [768, 0],
    [960, 0],
    [960, 8],
    [976, 8],
    [976, 16],
    [1152, 16],
  ],
  // the stone overhead, its top above the view; the holes between let the daylight in
  blocks: [
    [0, 96, 216, 136],
    [144, 352, 216, 144],
    [400, 592, 216, 144],
    // the squeeze: 48 px clear over a floor at 16
    [592, 736, 216, 64, { solid: true }],
    [736, 832, 216, 152],
    [896, 960, 216, 152],
    [960, 1008, 216, 88],
  ],
  // they go on over the view behind the holes in the stone overhead, as a hole with no wall behind
  // it showed on the rides as a square of sky
  backs: [
    [0, 224, 216, -32, 'back-hall'],
    [224, 544, 152, 64, 'back-niches'],
    [352, 400, 216, 152, 'back-hall'],
    [544, 752, 152, 16, 'back-roots'],
    // the hall's plain stones over the niches, which stop short of the ceiling here
    [752, 864, 216, 122, 'back-hall'],
    [752, 864, 122, 0, 'back-niches'],
    [864, 912, 216, 72, 'back-hall'],
    [912, 1008, 152, 0, 'back-niches'],
    [1008, 1152, 216, 138, 'back-hall'],
    [1008, 1152, 138, 16, 'back-niches'],
  ],
  dress: [
    [24, 'root-column', 'behind'],
    [68, 'candle-shelf-out', 56],
    [150, 'tun-moss'],
    [196, 'tun-mushrooms'],
    [20, 'hang-root-104', 'hang'],
    [180, 'hang-root-104', 'hang'],
    [270, 'hang-vine-104', 'hang'],
    [420, 'hang-root-104', 'hang'],
    [560, 'hang-vine-104', 'hang'],
    [690, 'hang-root-104', 'hang'],
    [780, 'hang-root-104', 'hang'],
    [930, 'hang-vine-104', 'hang', 12],
    [1000, 'hang-root-104', 'hang'],
    [60, 'rubble-pediment'],
    [100, 'pebbles'],
    [120, 'hang-root-104', 'sky'],
    [176, 'stones'],
    [250, 'tun-fern'],
    [260, 'niche-lamp', 40],
    [340, 'niche-candles', 40],
    [420, 'columns-leaning'],
    [430, 'niche-lamp', 40],
    [510, 'niche-candles', 40],
    [510, 'carved-pile'],
    [664, 'candle-shelf', 80],
    [700, 'well'],
    [740, 'tun-mushrooms'],
    [808, 'columns', 'behind'],
    [888, 'arch', 'behind'],
    [984, 'stele'],
    [984, 'niche-lamp', 84],
    [1028, 'lift-post-l', 'behind'],
    [1132, 'lift-post-r', 'behind'],
    [1080, 'lift-lintel', 112],
    // roots through the ceiling's underside, set at their height so the wide ones lie flat to it
    [52, 'tun-roots-m', 101],
    [290, 'tun-roots-l', 40],
    [470, 'tun-roots-l', 40],
    [556, 'tun-roots-m', 93],
    [785, 'tun-roots-m', 117],
    [920, 'tun-moss'],
  ],
  lights: TUNNEL_LIGHTS,
  // the block the roots let go into the lesson, which stays as the step up, and three bricks of the
  // squeeze's ceiling
  fallingBlocks: [
    { at: 208, trigger: 140, stays: true },
    { at: 616, trigger: 580 },
    { at: 664, trigger: 632 },
    { at: 712, trigger: 680 },
  ],
  // the prop in the hall: one blow knocks it out and its block comes down on whoever is under it
  timberProps: [{ at: 938 }],
  // the root curtain across the squeeze
  fences: [660],
  breakables: [
    [40, 'jar'],
    [280, 'crate'],
    [500, 'basket'],
    [900, 'jar'],
    [1000, 'sack'],
  ],
  waves: [
    { kinds: ['knife', 'vulture', 'bomber'], at: 300, from: 'right' },
    { kinds: ['shield'], at: 610, from: 'right' },
    { kinds: ['vulture', 'knife', 'shield', 'assassin'], at: 820 },
  ],
  exit: {
    kind: 'lift',
    at: 1040,
    width: 80,
    ride: 480,
    ease: [40, 50],
    // where the camera keeps a hero, so the road does not slide away under them as they step off
    arriveAt: 120,
    // the lift comes up in front of the roof's own stones, with no hole cut in them
    opening: false,
    art: 'rootLift',
  },
};
