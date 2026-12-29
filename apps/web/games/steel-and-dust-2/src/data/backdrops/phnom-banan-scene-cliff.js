// The cliff path is the road into the Shrine Cave: its first half still shows the stair's scene, its
// second half the cave's. Both have this one plate, the valley from high up, on the same columns, so
// nothing changes as the hero goes round the rock. The cave's scene takes `CLIFF_PLATE` for its own
// plate, spreads the layers and fronts in, and covers the valley with its cave back from offset -20
const VALLEY = 'valley-plate';

// columns the picture moves between the stair's stretch of the road and the cave's, 1644 further on
const TURN = 82;
const VALLEY_PARALLAX = TURN / 1644;
const STAIR_SHIFT = -20;

export const STAIR_PLATE = { name: VALLEY, parallax: VALLEY_PARALLAX, shiftX: STAIR_SHIFT };

export const CLIFF_PLATE = {
  name: VALLEY,
  parallax: VALLEY_PARALLAX,
  shiftX: STAIR_SHIFT - TURN,
};

// the rock's columns are the zone's offsets from here, on the road's own plane
export const CLIFF_FROM = -420;

export const CLIFF_LAYERS = [
  { name: 'cliff-spurs', parallax: 0.6, anchor: 'zone', shiftX: -250, once: true },
  { name: 'cliff-face', parallax: 1, anchor: 'zone', shiftX: CLIFF_FROM, once: true },
];

export const CLIFF_FRONTS = [
  { name: 'cliff-front', parallax: 1.2, anchor: 'zone', shiftX: -520, once: true },
];
