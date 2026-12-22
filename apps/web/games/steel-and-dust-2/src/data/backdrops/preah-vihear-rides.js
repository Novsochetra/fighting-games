// the two rides up Preah Vihear (src/render/ride/): the raiders' rope basket up the cliff from its
// foot to its rim, and their timber lift up the scaffold against the great wall of the top terrace.
// A shaft layer's `from` is how far above the zone left it starts; the cliff's ragged left edge
// leaves the open air on the left, where the plain sinks away below. Each cliff stretch overlaps
// the one under it by the 12 rows it fades in over; the swifts burst from their nest a fifth of
// the way up, the hawk sails down the open air past the basket, and the mist passes from 45 % on
export const PREAH_VIHEAR_RIDES = {
  basket: {
    carrier: {
      name: 'basket',
      lit: 'basket',
      top: 88,
      ropes: [12, 36, 64, 88],
      sway: { amount: 2, period: 90 },
      ropeSway: 1,
    },
    cue: 'light',
    // out in the open air: the zones carry no sky down the shaft, the cliff and the plain do
    openAir: true,
    shaft: {
      height: 1226,
      layers: [
        { name: 'ride-vista', parallax: 0.1, from: -215, fade: [0, 0.2, 0.8, 1] },
        { name: 'dock-wall', from: 0 },
        { name: 'shaft-cliff-mid', from: 358 },
        { name: 'shaft-cliff-high', from: 786 },
        { name: 'ride-hawk', parallax: 0.5, from: 227, x: 34 },
        { name: 'ride-swifts', parallax: 1.3, from: 164, x: 40, front: true },
        { name: 'ride-mist', from: 680, front: true },
      ],
    },
  },
  scaffold: {
    // dust shaking off the deck's planks and the hoist ropes swaying out of step
    carrier: {
      name: 'scaffold-lift',
      lit: 'scaffold-lift',
      top: 55,
      ropes: [8, 88],
      dust: true,
      ropeSway: 2,
    },
    cue: 'light',
    openAir: true,
    shaft: {
      height: 1296,
      layers: [
        // the bastion where it stands behind the back terrace (offset 1100, 140 into the lift's screen)
        { name: 'shaft-wall', from: 0, x: 140 },
        { name: 'shaft-wall-mid', from: 428, x: 140 },
        { name: 'shaft-wall-high', from: 856, x: 140 },
        { name: 'shaft-tower-left', x: 110, repeat: true },
        { name: 'shaft-tower-right', x: 232, repeat: true },
        { name: 'ride-swifts', parallax: 1.3, from: 300, x: 250, front: true },
        { name: 'ride-hawk', parallax: 0.6, from: 500, x: 330 },
        { name: 'shaft-posts-near', x: 18, parallax: 1.15, repeat: true, front: true },
        { name: 'shaft-posts-near', x: 326, parallax: 1.15, repeat: true, front: true },
      ],
    },
  },
};
