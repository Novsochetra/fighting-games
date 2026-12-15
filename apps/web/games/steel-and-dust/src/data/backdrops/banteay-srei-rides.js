// a shaft layer's `from` is how far above the zone left it starts
export const BANTEAY_SREI_RIDES = {
  bsFall: {
    // no flat slabs: the floor falls as its own broken paving (fall-debris)
    carrier: { slabs: 0 },
    cracked: true,
    hole: 'fall-hole',
    holeShaft: 'fall-hole-shaft',
    ambient: [
      { kind: 'ash', plane: 'front', count: 30, drift: 0.6, wind: -0.1 },
      { kind: 'bats', plane: 'front', period: 150, y: 70, during: [0.2, 0.7] },
    ],
    cue: 'dust',
    wash: 0.25,
    shaft: {
      height: 684,
      // the galleries come up under open smoke, so no course of stone is laid over their sky
      seams: 'under',
      layers: [
        { name: 'fall-shaft' },
        // a shaft of dawn light down from the hole, behind the heroes so its dust never greys them
        { name: 'fall-light', x: 72 },
        { name: 'fall-embers', parallax: 1.5, repeat: true, front: true },
        { name: 'fall-debris', parallax: 0.45, repeat: true, front: true },
      ],
    },
  },
  bsHoist: {
    carrier: {
      name: 'hoist-lift',
      top: 71,
      sway: { amount: 1, period: 140 },
      // its lantern lit, the ride's ready cue
      frames: [{ at: 0, name: 'hoist-lift-glow' }],
    },
    ambient: [
      { kind: 'ash', color: 'liftDust', plane: 'front', count: 28, during: [0, 0.3] },
      {
        kind: 'gusts',
        color: 'glints',
        plane: 'front',
        count: 10,
        speed: 1.2,
        length: 26,
        top: 20,
        bottom: 90,
        alpha: 0.5,
        during: [0.8, 1.01],
      },
      { kind: 'bats', plane: 'front', period: 260, y: 50, during: [0.25, 0.55] },
      { kind: 'birds', plane: 'back', period: 240, y: 40, during: [0.7, 1.01] },
      {
        kind: 'motes',
        plane: 'front',
        count: 12,
        drift: 0.4,
        top: 20,
        bottom: 200,
        during: [0.6, 1.01],
      },
    ],
    events: [
      { kind: 'sparks', during: [0, 0.42], count: 24 },
      { kind: 'beam', during: [0.27, 0.36], x: 60, picture: 'beam-falling', glow: 'halo-fire' },
      { kind: 'arrows', during: [0.4, 0.6], volleys: 3, each: 3, glow: 'halo-torch' },
    ],
    cue: 'light',
    opening: { shaft: 'hoist-opening-shaft', curb: 'hoist-opening-curb' },
    shaft: {
      height: 832,
      // the yard's wall goes on up as the shaft, so no course of stone is laid across it
      seams: 'under',
      layers: [
        // the wall behind the siege yard (its last screen's back, the road's 184 rows over its
        // foot) goes on up as the shaft, and its first rows again close it over the top
        { name: 'shaft-terrace', from: -184 },
        { name: 'shaft-terrace', from: 0, rows: 184 },
        { name: 'hoist-chain', x: 143, repeat: true },
        { name: 'hoist-weight', x: 290, from: 300, parallax: 2 },
        // the treadwheel and the terrace's edge: the ride scrolls a screen and the shaft (1048), so
        // from 916 its floor row (67 over the foot of its 151 rows) ends on the terraces' walk line,
        // row 168
        { name: 'hoist-head', from: 916, x: 6 },
        { name: 'hoist-frame', x: 18, parallax: 1.15, repeat: true, front: true },
        { name: 'hoist-frame', x: 340, parallax: 1.15, repeat: true, front: true },
      ],
    },
  },
};
