// the stone and the water of the Drowned Causeway, and the light on them: all that is laid before
// anything stands on its road

// what lies under the water stands on the screen's 224th row, this far under the road's line, and
// the drowned things on its 218th
const DEEP = -40;
const BED = -34;
export const WEIR_HEAD = 56;

// a thing on the bed, set from the rise of the ground over it
const sunk = (offset, ground, name) => [offset, name, BED - ground];
const deep = (offset, ground, name) => [offset, name, DEEP - ground];

// rubble slid off every drowned wall and pier, where it ends, so none does in a ruled line
const SLOPES = [
  deep(-184, 0, 'cw-slope-foot'),
  deep(-104, 0, 'cw-slope-foot'),
  deep(66, WEIR_HEAD, 'cw-mound'),
  deep(236, 48, 'cw-slope-foot'),
  deep(330, 24, 'cw-slope-low'),
  deep(420, 0, 'cw-heap'),
  deep(546, 64, 'cw-slope-left'),
  deep(616, 64, 'cw-slope-right'),
  deep(934, 48, 'cw-slope-left'),
  deep(1022, 56, 'cw-slope-foot'),
];

const UNDERWATER = [[124, 'cw-deep', 'behind', DEEP - WEIR_HEAD], sunk(214, 46, 'cw-sunk-lintel')];

// each run of arches from the screen's row it starts on down to its foot at 224, set from the ground
// over its left end; the water's light on it, over the line only
const ARCHES = [
  [150, 'cw-arch-quay', -85],
  [150, 'cw-quay-light', -44],
  [524, 'cw-arch-great', -94],
  [524, 'cw-arch-light', -52],
  // the shaft of light falls behind the gate, on the island seen through it
  [544, 'cw-beam-span', 'behind', -96],
  [553, 'cw-gate', 'behind', -14],
  [553 + 74, 'cw-gate-crown', 'behind', 82],
];

// the shadows' picture ends on the screen's row 204
const SHADE = [[20, 'cw-shadows', -20]];

// the first gold of the morning over all of the road but who walks on it, thinning toward the pillars;
// its picture ends on the screen's last row
export const CAUSEWAY_DAWN = [[-150, 'cw-dawn', -32]];

// the arches lie over the kit's stones, the rubble over the arches
export const CAUSEWAY_STONE = [...UNDERWATER, ...ARCHES, ...SLOPES, ...SHADE];
