// the rides between Ta Prohm's zones: the Yard's floor that breaks and drops the heroes into the
// Tunnels, and the root lift that carries them up its shaft to the Gallery Roof
// (src/render/ride/). A shaft layer's `from` is how far past the zone left it starts
const FRONT = { name: 'shaft-front', parallax: 1.25, front: true };

export const TA_PROHM_RIDES = {
  yardFall: {
    // the broken floor falls with the heroes as eight slabs of the Yard's own paving
    carrier: { slabs: 8 },
    cue: 'dust',
    wash: 0.25,
    shaft: { height: 684, layers: [{ name: 'fall-shaft' }, FRONT] },
  },
  rootLift: {
    // its root cable runs up from the knot over the deck out of the view
    carrier: {
      name: 'lift',
      lit: 'lift-lit',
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
        { ...FRONT, parallax: 1.3, repeat: true },
      ],
    },
  },
};
