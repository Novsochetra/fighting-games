import { ROAD_FIRES, ROAD_GROUND } from './23-preah-khan-road-ground.js';

// few things, so that each screen has one that is seen first: the white tree, the mound, the bridge, the kiln
const ON_THE_WAY = [
  [-206, 'road-tuft'],
  [-34, 'bare-tree', 'behind'],
  // its last leaves, each on its own stalk
  [-34, 'red-leaves', 54],
  // on a bough of the white tree, clear of the mission's title
  [1, 'squirrel', 101],
  [-36, 'tree-foot-grass'],
  [-8, 'road-tuft'],
  [164, 'road-tuft'],
  // in the first arch
  [459, 'road-butterfly', 31],
  [438, 'sparrows', 'top'],
];

// the locked screen before the gate: the stone elephant looks at it over the tunnel. What stands under the tunnel's roof goes
// before the dike, whose stones hold it
const GATE = [
  [852, 'road-elephant', 'behind', -1],
  [852, 'road-earth', -40],
  [996, 'road-tunnel-roof'],
  [1020, 'road-dike', -40],
  [861, 'road-tuft'],
  // on the beam of the gate
  [1097, 'gate-pigeon', 'top', 62],
  [1121, 'gate-pigeon-left', 'top', 62],
];

export const ROAD_DRESS = [...ROAD_GROUND, ...ROAD_FIRES, ...ON_THE_WAY, ...GATE];
