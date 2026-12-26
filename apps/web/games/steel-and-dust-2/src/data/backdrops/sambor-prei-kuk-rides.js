import { FIG_FALL_AIR, FIG_FALL_CHUNKS, FIG_FLOOR } from './sambor-prei-kuk-fig-fall.js';
import { HIGH_SHAFT_PIECES, LOW_SHAFT_PIECES } from './sambor-prei-kuk-hoist-walls.js';
import { FLOCK } from './sambor-prei-kuk-wings.js';

const HOIST = {
  name: 'sp-hoist',
  lit: 'sp-hoist-lit',
  top: 74,
  ropes: [53],
  glow: [78, 36],
  // its lantern is lit the moment the last raider is down: step aboard
  glows: [{ name: 'halo-lamp', at: [78, 36], size: [34, 34], alpha: 0.85 }],
  ropeSway: 1,
  dust: true,
  sway: { amount: 1, period: 140 },
};

// lamps in the raiders' galleries, a halo breathing on each
const LOW_WALL = {
  name: 'sp-shaft-dig-low',
  lights: [[320, 104]],
};

// the Gallery's own back wall, its last row on the walk line
const GALLERY_WALL = {
  name: 'gallery-wall',
  lights: [[70, 142]],
};

const SHAFT_DUST = { kind: 'motes', plane: 'front', count: 14, drift: 0.4, top: 20, bottom: 200 };

// a shaft layer's `from` is how far past the zone left it starts: under it on the fall, over it on
// the hoist
export const SAMBOR_PREI_KUK_RIDES = {
  figFall: {
    carrier: { slabs: 0 },
    breaks: FIG_FLOOR,
    hole: 'fall-hole',
    holeShaft: 'fall-hole-shaft',
    holeAlone: true,
    holeRise: 8,
    // its light is painted (fi-fall-beam), slanted and wider as it goes down
    holeLight: false,
    cue: 'arrow',
    wash: 0.2,
    ambient: [...FIG_FALL_AIR, SHAFT_DUST],
    shaft: {
      height: 684,
      // its last rows are the Dig's own earth and wells, so nothing is laid over the Dig's top
      seams: 'under',
      layers: [
        {
          name: 'fall-shaft',
          lights: [[272, 514]],
        },
        { name: 'fall-roots', parallax: 1.25, front: true },
        // thinning out as he comes down onto the Dig's heap, where the roof over the rest is whole
        { name: 'fall-debris', parallax: 0.45, repeat: true, front: true, fade: [0, 0, 0.8, 0.95] },
        ...FIG_FALL_CHUNKS,
      ],
    },
  },
  // one screen of the raiders' own diggings, up to their gallery
  brickHoistLow: {
    carrier: HOIST,
    cue: 'light',
    // the Dig's rubble goes down with its band, not gone the moment the hoist sets off
    carryFronts: true,
    opening: { shaft: 'hoist-low-shaft', curb: 'hoist-low-curb' },
    ambient: [SHAFT_DUST],
    shaft: {
      height: 216,
      // its earth and the well in it are the Dig's own, row for row, and at its top the Gallery's
      seams: false,
      layers: [
        LOW_WALL,
        // and the Gallery's own, which stands as high as its walk line
        { ...GALLERY_WALL, from: 216 },
        ...LOW_SHAFT_PIECES,
      ],
    },
  },
  // and on through what the temple stands on, out into noon
  brickHoist: {
    // its rope runs up to the block under the terrace's sheer legs (te-hoist-head)
    // and its lamp pales as it comes up into the noon
    carrier: { ...HOIST, ropeTop: 84, ropeStills: true, daylight: [0.6, 0.85] },
    // and the light over the top of the screen with it, as the sky itself comes down behind it
    daylight: [0.8, 0.9],
    cue: 'light',
    // the terrace's crowns come down into its corners as he rides up under them; the Gallery's
    // hanging roots stay behind, cut flat where they leave the screen
    carryFronts: 'standing',
    // nothing cut out of the terrace's face behind it but the shade it throws there
    opening: { shaft: 'hoist-opening-shaft' },
    ambient: [SHAFT_DUST, { ...FLOCK, period: 240, y: 40, during: [0.8, 1.01] }],
    shaft: {
      height: 716,
      // the wall's own top is what the terrace stands on, stone by stone under its face, and nothing is
      // laid over it
      seams: false,
      layers: [
        { ...GALLERY_WALL, from: -184 },
        // its brick and the figs' roots go on from the Gallery's, past one last lamp and the candles
        // before the false door
        {
          name: 'sp-shaft-dig',
          from: 32,
          lights: [
            [59, 557],
            [203, 405],
          ],
        },
        // the wall's own rows over the Gallery's top, in the light of its zone
        { name: 'sp-shaft-gallery' },
        ...HIGH_SHAFT_PIECES,
        { name: 'sp-basket', x: 290, from: 300, parallax: 2 },
      ],
    },
  },
};
