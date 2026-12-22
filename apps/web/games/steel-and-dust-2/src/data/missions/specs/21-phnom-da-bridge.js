const RISE = 48;
const PLACE = 64;
const PLACES = 4;
const FROM = -PLACE * PLACES;
const ROAD = 300;
// the pictures of the posts are laid by their middles, their rope ends on the bridge's
const NEAR_POST = FROM - 18;
const FAR_POST = 13;

// the rope bridge from the village's head deck to the hill's red bank, on the road before the
// Laterite Cut, level at the height of both. It comes down behind whoever walks it, and a fall puts
// him out on the hill's side. Spread it into the Cut's own lists
export const HILL_BRIDGE = {
  gullies: [[FROM, 0, 'pool', 'onward']],
  fallingPlanks: Array.from({ length: PLACES }, (_, i) => [FROM + PLACE * (i + 0.5), RISE]),
  dress: [[FAR_POST, 'bridge-post-far']],
};

// the post it starts from stands on the village's own ground: into the dress of a village this wide
export const bridgeHeadOf = (width) => [[width + ROAD + NEAR_POST, 'bridge-post-near']];
