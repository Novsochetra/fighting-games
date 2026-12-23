// a stone block roped to a derrick's jib that swings across the road like a pendulum
export const DERRICK = {
  halfWidth: 13,
  height: 26,
  // how far over the block its ropes meet, where the picture has not loaded
  sling: 12,
  // the rope creaks tight and the block shakes this long before it is let go
  loosed: 40,
  // shares of a beat it takes to reach its whole swing, and to hang still again
  build: 0.5,
  settle: 2,
  // slower than this share of its fastest, toward the ends of its swing, it only hangs there and strikes
  // nobody, nor whoever is under it then as it swings away from him
  harmless: 0.68,
  // it strikes with its leading side: whoever is no further than this behind its middle
  behind: 4,
  // it brushes dust off a floor this close under it
  brush: 6,
  // its shadow is dark once it is this low, and gone this high
  shadow: 70,
};
