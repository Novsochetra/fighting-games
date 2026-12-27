// All that the galleries' own list lays left of the split tower, from the jamb he falls past to the bay: ChatGPT's own
// stones, cut and laid by `pk_hall_painted.py`, which prints these lines.

// the wall he falls along with what is left of the hall's, its two pillars, and over them the broken vault
const WALLS = [
  [103, 'landing-wall', 'behind', -32],
  [134, 'pillar-hall-west', 'behind'],
  [232, 'pillar-hall-east', 'behind'],
  [112, 'vault', 47],
];

// what he walks on: the landing over its low arch, where the raiders left a lamp, the hall's floor, and the slab that
// fell from it, whose end lies under the floor's
const FLOORS = [
  [64, 'landing-arch', 'behind', -90],
  [74, 'drain-lamp', 'behind', -80],
  [16, 'landing-front', -90],
  [227, 'fallen-slab', -46],
  [128, 'hall-front', -58],
  [0, 'jamb', -248],
];

export const GALLERY_WEST = [...WALLS, ...FLOORS];
