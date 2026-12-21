// the rides between Ta Prohm's zones: the Yard's floor that breaks and drops the heroes into the
// Tunnels, and the root lift that carries them up its shaft to the Gallery Roof
// (src/render/ride/). A shaft layer's `from` is how far past the zone left it starts
const FRONT = { name: 'shaft-front', parallax: 1.25, front: true };

export const TA_PROHM_RIDES = {
  yardFall: {
    // the Yard's leaves go up with it, not out in one frame
    carryFronts: true,
    // no flat slabs: the floor falls as its own broken paving (fall-debris), out of a hole with
    // broken brick sides (fall-hole, fall-hole-shaft)
    carrier: { slabs: 0 },
    hole: 'fall-hole',
    holeShaft: 'fall-hole-shaft',
    holeAlone: true,
    cue: 'dust',
    wash: 0.25,
    shaft: {
      height: 684,
      layers: [
        { name: 'fall-shaft' },
        { name: 'fall-debris', parallax: 0.45, repeat: true, front: true },
        FRONT,
      ],
    },
  },
  rootLift: {
    // the Roof's leaves and ferns come in as the lift lands, not in one frame after it
    carryFronts: true,
    // its root cable runs up from the knot over the deck out of the view
    carrier: {
      name: 'lift',
      lit: 'lift-lit',
      // a twisted root, as the lift's own roots are, not a line of rope
      rope: 'lift-rope',
      top: 37,
      ropes: [59],
      sway: { amount: 1, period: 120 },
    },
    shaft: {
      height: 1368,
      layers: [
        { name: 'shaft-low', from: 0 },
        { name: 'shaft-high', from: 684 },
        { name: 'shaft-band', from: 656 },
        // its vines start and end in points, never on a straight cut
        { ...FRONT, name: 'shaft-front-tips', parallax: 1.3 },
        { ...FRONT, parallax: 1.3, from: 228, repeat: true },
        { ...FRONT, name: 'shaft-front-ends', parallax: 1.3, from: 228 + 684 * 2 },
      ],
    },
  },
};
