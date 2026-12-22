// the cave under the east rim's lip, where the raiders keep what they mean to carry off, and the crack
// in the rim the way up out of the bed
export const RIM_CAVE = [
  [574, 'wall-root-b', 10],
  [586, 'wall-crack-a', 14],
  [558, 'hang-root', 'hang'],
  [600, 'hang-creep', 'hang'],
  [552, 'ra-column'],
  [570, 'ra-wood'],
  [610, 'oil-lamp'],
  [560, 'ra-grass-dun-sway', 'top'],
  [600, 'ra-thorn-low-b-sway', 'top'],
  [650, 'ra-grass-fan-sway'],
  [649, 'ra-crest-cave', 'behind', -10],
  [622, 'ra-cave-end', 'behind', 30],
];

// the wide east rim: a shelf of its wall, the raiders' lookout with their shelter under it, and the
// sledge they haul bricks on
export const EAST_RIM = [
  [726, 'ra-cast-deck'],
  [672, 'ra-ledge-b', -44],
  [675, 'ra-grass', -18],
  [696, 'hang-root', 'hang'],
  [706, 'ra-wood', -56],
  [720, 'lantern', -52],
  [738, 'rd-gourds', -56],
  [720, 'ra-hollow-wide', 'behind', -56],
  [776, 'ra-split-c', -62],
  [672, 'ra-nook', 'behind'],
  [672, 'ra-lookout-wall', 'behind', -17],
  [650, 'ra-grass-b-sway', 'top'],
  [664, 'ra-brazier'],
  [738, 'ra-shelter'],
  [696, 'ra-devil'],
  [714, 'squirrel-run'],
  [796, 'ra-thorn-sway'],
];

// the wind-cut arch: the far plain seen under it, roots down from its span, the scaffold up the far side
export const RAVINE_ARCH = [
  [840, 'ra-stones-wedge'],
  [806, 'ra-sand-40'],
  [811, 'ra-thorn-low-sway'],
  [924, 'ra-thorn-low-b-sway'],
  [876, 'ra-devil'],
  [896, 'ra-hare'],
  [902, 'hang-root', 'hang'],
  [836, 'ra-grass-fan-sway', 'top'],
  [872, 'ra-stones-low', 'top'],
  [918, 'ra-thorn-low-sway', 'top'],
  [948, 'ra-grass-b-sway'],
  [935, 'ra-crest-arch', 'behind', -12],
  [1012, 'ra-stones-flat'],
  [1084, 'ra-scaffold', -32],
  [1138, 'ra-grass-tall-sway'],
];

// the straw of every deck and step that ends in the open droops over its end: how far each hem's foot is
// from the ground there, its walk line 24 over it
export const EAST_HEMS = [
  [624, 'ra-hem-r-a', 8],
  [641, 'ra-hem-l-b', -24],
  [656, 'ra-hem-l-a', -24],
  [641, 'ra-hem-l-a', 40],
  [687, 'ra-hem-r-b', 24],
  [691, 'ra-hem-r-b', -38],
  [927, 'ra-hem-r-b', 40],
  // the arch's floor runs in under the rock at both its ends
  [801, 'ra-hem-l-a', -24],
  [927, 'ra-hem-r-a', -24],
];

const EXIT_FIG = 1304;

// the rim on past the scaffold, a crag of it and down again to where the fig ruin's brick starts: its
// roots already over the edge and through the roof of a hollow, which has cracked and lets the day in on
// what fell
export const RAVINE_OUT = [
  [1216, 'ra-slab-fall'],
  [1158, 'ra-thorn-low-b-sway'],
  [1248, 'ra-thorn-low-sway'],
  [1201, 'ra-hem-l-b', -96],
  [1231, 'ra-hem-r-b', -96],
  [1238, 'ra-hollow-day', 'behind', -98],
  [1213, 'hang-fig-32', -58],
  [1240, 'ra-day-crack', -35],
  [1238, 'ra-day-dust', -98],
  [1276, 'ra-let-in-a', 'behind', -52],
  [1280, 'ra-let-in-b', 'behind', -87],
  [1255, 'ra-day-sprout', -88],
  [1258, 'ra-day-heap', -96],
  [1304, 'fi-grip-a'],
  [EXIT_FIG, 'ra-exit-fig', 'behind'],
  [EXIT_FIG, 'ra-exit-crown', 71],
  [1322, 'ra-grass-sway'],
];
