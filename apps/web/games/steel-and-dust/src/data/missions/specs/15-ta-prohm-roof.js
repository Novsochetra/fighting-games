// Ta Prohm's Gallery Roof, on the ridges of the galleries among the crowns: out of the shaft onto
// the roof, a fight, a root bridge over open air, a tree astride the ridge, a gallery with no roof
// left, to drop into or to cross on its hanging stones, a fight the roots join, the hanging stones
// over the second gap, and the fallen trunk that leads to the Great Tree
export const GALLERY_ROOF = {
  label: 'Gallery Roof',
  scene: 'roof',
  screens: 4,
  tiles: 'tpRoof',
  // the zone starts 4 px into a tile cell, so its steps and banks stand 4 px short of a cell's edge
  // from here, where the stones are drawn, and what joins them (the bridge, the gallery) meets them
  ground: [
    [-300, 120],
    [0, 120],
    [0, 48],
    [572, 48],
    [636, 64],
    [652, 64],
    [652, 80],
    [796, 80],
    [796, 16],
    [1004, 16],
    [1004, 32],
    [1020, 32],
    [1020, 48],
    [1244, 48],
    [1388, 48],
    [1532, 48],
    [1836, 48],
  ],
  // two gaps open to the air, the roofless gallery far below in the first, and under the trunk
  moats: [
    [572, 636, 'air', 'gap-deep'],
    [1244, 1388, 'air', 'gap-deep'],
    [1532, 1836, 'air'],
  ],
  platforms: [
    { at: 572, width: 64, top: 48, kind: 'rootBridge', solid: true },
    { at: 840, width: 32, top: 96, kind: 'hangingStone' },
    { at: 912, width: 32, top: 112, kind: 'hangingStone' },
    { at: 1280, width: 32, top: 48, kind: 'hangingStone' },
    { at: 1336, width: 32, top: 64, kind: 'hangingStone' },
    // the fallen trunk's deck, nobody drops through it
    { at: 1500, width: 380, top: 48, kind: 'tpTrunk', solid: true },
  ],
  dress: [
    [36, 'roof-fern'],
    // clear of the lift, which lands at 120 to 200
    [246, 'monkey-sit2'],
    [310, 'roof-leaves'],
    [796, 'gallery-wall', 'behind'],
    [420, 'rope-pots'],
    [540, 'stones'],
    [690, 'tree-leg-l', 'behind'],
    [772, 'tree-leg-r', 'behind'],
    [732, 'monkey-sit'],
    [896, 'hang-root-104', 'sky'],
    [1296, 'hang-root-104', 'sky'],
    [1352, 'hang-root-104', 'sky'],
    [1060, 'crate-stack'],
    [1150, 'sledge'],
    [1200, 'hoist-roof'],
    [1420, 'roof-fern'],
    [1480, 'roof-leaves'],
    [470, 'roof-moss'],
    [1110, 'roof-moss'],
  ],
  breakables: [
    [70, 'crate'],
    [500, 'jar'],
    [700, 'basket'],
    [860, 'sack'],
    [920, 'jar'],
    [956, 'basket'],
    [980, 'crate'],
    [1210, 'jar'],
  ],
  // the tree's roots strike through the second roof while its last wave fights there
  rootStrikes: [
    { at: 1120, every: 260, first: 120, glow: 'amber' },
    { at: 1184, every: 260, first: 250, glow: 'amber' },
  ],
  waves: [
    { kinds: ['knife', 'sling', 'scrapper'], at: 420 },
    // the Vine Raiders drop on their ropes out of the tree's crown, and the knife comes over the
    // bridge: from the right he would be in the low gallery under a wall too tall to hop
    { kinds: ['vineman', 'knife', 'vineman'], at: 700, from: 'left' },
    { kinds: ['shield', 'knife', 'assassin', 'roller'], at: 1130 },
  ],
};
