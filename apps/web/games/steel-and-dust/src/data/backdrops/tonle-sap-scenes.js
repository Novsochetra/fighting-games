// each Tonle Sap zone's own scene, in assets/backdrops/tonle-sap/: a near layer behind the fight
// and a front layer before it, each laid across its zone and only there
// (src/render/scene/zone-scenes.js). `lights` are the [x, y] spots in a layer where its lamps and
// lanterns burn, at the middle of each cluster of its brightest warm pixels; each glows with an
// additive halo that flickers
export const TONLE_SAP_SCENES = {
  village: {
    layers: [
      {
        name: 'village-near',
        parallax: 0.45,
        lights: [
          [79, 164],
          [82, 130],
          [101, 93],
          [140, 141],
          [202, 122],
          [212, 159],
          [283, 89],
          [292, 117],
          [431, 143],
          [447, 144],
          [495, 125],
        ],
      },
    ],
    fronts: [
      {
        name: 'village-front',
        parallax: 1.2,
        // the post, lantern and prow stand in the water before the boardwalk, under the fight
        offsetY: 46,
        lights: [
          [48, 174],
          [50, 149],
          [51, 125],
          [77, 162],
        ],
      },
    ],
  },
  market: {
    layers: [
      {
        name: 'market-near',
        parallax: 0.45,
        lights: [
          [12, 135],
          [16, 111],
          [40, 160],
          [65, 111],
          [69, 135],
          [117, 162],
          [151, 136],
          [175, 124],
          [269, 128],
          [326, 128],
          [362, 138],
          [391, 111],
          [424, 112],
          [482, 122],
          [567, 122],
          [591, 123],
          [632, 123],
        ],
      },
    ],
    fronts: [
      {
        name: 'market-front',
        parallax: 1.2,
        lights: [
          [65, 40],
          [92, 50],
          [125, 54],
          [158, 74],
          [186, 54],
          [221, 63],
          [246, 40],
        ],
      },
    ],
  },
  lake: {
    layers: [
      {
        name: 'lake-near',
        parallax: 0.25,
        lights: [
          [65, 113],
          [416, 136],
        ],
      },
    ],
    // only the reeds, low in the water: the mooring post that drifted over the decks hid the fight
    fronts: [{ name: 'lake-posts', parallax: 1.5, offsetY: 36, lights: [] }],
  },
  pool: {
    layers: [
      {
        name: 'pool-near',
        parallax: 0.45,
        lights: [
          [125, 164],
          [142, 167],
        ],
      },
    ],
    // the lilies and the root arch sit low, clear of the boss, who is long and low
    fronts: [
      // water before the raft, still with the play plane, so the raft floats in it
      { name: 'pool-water', parallax: 1, lights: [] },
      { name: 'pool-front', parallax: 1.15, offsetY: 16, lights: [] },
    ],
  },
};
