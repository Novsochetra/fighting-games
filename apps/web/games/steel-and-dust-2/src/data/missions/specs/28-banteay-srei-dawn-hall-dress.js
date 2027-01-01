// each piece's left edge from the zone's left wall, 8 further on than its design in Pixelize has it
// (scene 11), and its foot over the ground under that edge; the pool's floor lies 24 under the road

const BACK = [
  [600, 'hall-pillar-broken', 'behind', 0],
  [740, 'hall-pillar-broken', 'behind', 0],
  [196, 'hall-bridge-long', 'behind', -88],
  [471, 'hall-bridge-short', 'behind', -47],
  [545, 'hall-machine', 'behind', 63],
  [790, 'hall-mouth', 'behind', 2],
  [952, 'hall-pump', 'behind', 6],
  // the old tank's broken underside, over the way through
  [556, 'hall-under', 'behind', -20],
];

const NEAR = [
  [70, 'hall-heap', 'ground', -2],
  [16, 'hall-tripod', 'ground', -2],
  [156, 'hall-candles', 'ground', -2],
  [584, 'hall-mushrooms', 'ground', 78],
  [942, 'hall-mushrooms-small', 'ground', -1],
  [52, 'hall-fern-small', 'ground', -2],
];

export const HALL_DRESS = [...BACK, ...NEAR];
