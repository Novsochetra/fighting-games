// where the painting of the whole road begins: at the edge of the outer gate's own picture
const ROAD_FROM = -4;

// the raiders fear the great tree, so its supper stands up on its stones
const TREE = [
  [712, 'field-tray'],
  [676, 'squirrel', 83],
];

// somebody still keeps the library's door, though the raiders' crane stands on its terrace
const LIBRARY = [
  [762, 'field-lotus-pot'],
  [820, 'field-lotus-pot'],
  [873, 'field-crane'],
];

const COURT = [[962, 'frog-off']];

// creepers out of the leaves over the screen, [x, how long]
const HUNG = [
  [118, 76],
  [396, 60],
  [470, 92],
  [990, 60],
];

// the first wall of the roofs, off the painting of their road: their own zone lays the rest of it. The ground it is
// measured from is 56 over the road there
const ROOFS = [[1264, 'roofs-road', -56]];

export const FIELD_DRESS = [
  // the stones of the whole road and the temple on them, before all that stands there
  [ROAD_FROM, 'field-road'],
  ...ROOFS,
  ...TREE,
  ...LIBRARY,
  ...COURT,
  ...HUNG.map(([x, long]) => [x, `field-creeper-${long}`, 'sky']),
];
