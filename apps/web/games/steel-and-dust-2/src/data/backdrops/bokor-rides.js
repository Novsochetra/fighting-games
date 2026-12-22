export const BOKOR_RIDES = {
  cableCar: {
    carrier: {
      // the cable is part of the picture, so at the head station it ends at the car and does not
      // run on through the chapel
      name: 'cable-car-arrived',
      top: 74,
      // once the cliff has gone no rock hides the cable past the car, so `strong-through` runs it
      // on off the screen's edge until the Heath's rock comes down behind it
      frames: [
        { at: 0.24, name: 'cable-car-glow-weak' },
        { at: 0.32, name: 'cable-car-glow-strong' },
        { at: 0.5, name: 'cable-car-glow-strong-through' },
        { at: 0.67, name: 'cable-car-glow-weak' },
        { at: 0.76, name: 'cable-car-arrived' },
      ],
      sway: { amount: 1, period: 110 },
    },
    cue: 'light',
    openAir: true,
    // so the Heath's `ride: false` layers come down with its band, not hang on the still sky
    carryLayers: true,
    // inside the white-out, so the sea never shows again after the cloud
    skyFade: [0.5, 0.62],
    shaft: {
      height: 1080,
      layers: [
        // above the cloud the Heath's own rock (heath-skirt-cliff) takes over, so nothing has sky
        // under it
        { name: 'shaft-cliff-tall', from: 0, x: 154 },
        { name: 'ride-wisp-a', from: 143, x: 112 },
        { name: 'ride-wisp-b', from: 300, x: 150 },
        { name: 'fog-veil-90', from: 380 },
        { name: 'ride-fog-band', from: 470, front: true },
        // to hide the cliff's dithered foot and where the Heath's rock ends under the cloud
        { name: 'ride-fog-band', from: -40 },
        { name: 'ride-fog-band', from: 540 },
        // under the car the whole way up, sinking 72 px over the ride as the deck does, so nothing
        // of the road left below hangs in clear air
        {
          name: 'ride-fog-floor',
          from: -248,
          parallax: 72 / 1296,
          drift: -0.15,
          front: true,
          fade: [0.001, 0.012, 0.86, 0.95],
        },
        // so fog and not sky lies under the Heath's tiles and its rock hangs out of it
        { name: 'ride-fog-band', from: 990 },
        { name: 'fog-veil-90', from: 640, front: true },
        // so the Heath's rock gathers out of the cloud rather than standing there all at once; they
        // come in slower than they go so the car's lantern still shows through
        ...[544, 584, 624, 664, 704, 744, 784, 824, 864].map((from) => ({
          name: 'ride-fog-band',
          from,
          front: true,
          fade: [0.6, 0.68, 0.64, 0.74],
        })),
      ],
    },
  },
  ballroomFall: {
    // no flat slabs: the floor falls as its own broken boards and paving (fall-debris)
    carrier: { slabs: 0 },
    hole: 'fall-hole',
    holeShaft: 'fall-hole-shaft',
    holeAlone: true,
    holeRise: 8,
    // the Cellars light their own landing
    holeLight: false,
    cue: 'dust',
    wash: 0.25,
    shaft: {
      height: 684,
      layers: [
        { name: 'fall-shaft' },
        { name: 'fall-debris', parallax: 0.45, repeat: true, front: true },
        { name: 'ride-bats', parallax: 1.4, from: 30, x: 200, front: true },
      ],
    },
  },
  goodsLift: {
    carrier: {
      // the picture's chains end at its cross-head beam, so none runs up into the roof's open sky
      name: 'goods-lift',
      top: 66,
      sway: { amount: 1, period: 140 },
      frames: [{ at: 0, name: 'goods-lift-glow' }],
    },
    ambient: [
      { kind: 'ash', color: 'liftDust', plane: 'front', count: 28, during: [0, 0.1] },
      { kind: 'ash', color: 'liftDust', plane: 'front', count: 28, during: [0.9, 1.01] },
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
    ],
    cue: 'light',
    opening: { shaft: 'lift-opening-shaft', curb: 'lift-opening-curb' },
    shaft: {
      height: 832,
      layers: [
        { name: 'shaft-hotel-long', from: 0 },
        { name: 'ride-bats', parallax: 1.3, from: 768, x: 120, front: true },
        { name: 'lift-rail-near', x: 18, parallax: 1.15, repeat: true, front: true },
        { name: 'lift-rail-near', x: 346, parallax: 1.15, repeat: true, front: true },
      ],
    },
  },
};
