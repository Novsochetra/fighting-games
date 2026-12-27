import { STONE_FEET } from '../../foot-dust.js';
import { GALLERY_DRESS } from './23-preah-khan-gallery-dress.js';
import {
  GALLERY_BACKS,
  GALLERY_GROUND,
  GALLERY_HOLLOWS,
  GALLERY_VAULT,
  col,
} from './23-preah-khan-gallery-ground.js';
import { GALLERY_LIGHTS } from './23-preah-khan-gallery-lights.js';
import { deck, groundOf } from './22-sambor-prei-kuk-kit.js';
import { cover, hide } from './23-preah-khan-tells.js';

export const FALLEN_GALLERIES = {
  label: 'The Fallen Galleries',
  scene: 'gallery',
  screens: 2.5,
  tiles: 'pk-gallery',
  // under the painted stones only a bare fill, without a coping or petals of the kit's own over them or in the water
  materials: [[0, 1120, 'pk-laterite']],
  footDust: STONE_FEET,
  dust: 'galleryDust',
  burstLooks: { pkSplash: 'pkSplashBrown', pkPlop: 'pkPlopBrown', pkShards: 'pkShardsBrown' },
  ground: groundOf(col, GALLERY_GROUND, { end: 960 }),
  // one water from the jamb on to the end of the moat's near quay (its 84), so no seam on the road
  shallows: [[0, 1344]],
  hollows: GALLERY_HOLLOWS,
  blocks: GALLERY_VAULT,
  backs: GALLERY_BACKS,
  platforms: [
    deck(col, [24, 29], 80, { kind: 'pkRoof80', roof: true }),
    deck(col, [37, 41], 64, { kind: 'pkRoof64', roof: true }),
  ],
  fallingPlanks: [
    [488, 80, 48, 'slab'],
    [568, 64, 48, 'slabB'],
  ],
  // the plug, wedged in the second hole between the corbels
  fallingBlocks: [{ at: 208, trigger: 184, foot: 110, warn: 60, dust: 'galleryDust' }],
  timberProps: [{ at: 256, drop: 37, rise: 22 }],
  covers: [cover(164, 'jars'), cover(800, 'pediment')],
  ambience: { cave: 0.35, dryWind: 0.2 },
  lights: GALLERY_LIGHTS,
  dress: GALLERY_DRESS,
  breakables: [
    [229, 'jar', 0, 0, { look: [42, 43] }],
    [365, 'jar', 0, 0, { look: [40, 41] }],
    [399, 'jar', 'top', 0, { look: [38, 39] }],
    // clear of the ration, which the road lays at 444
    [407, 'sack', 0, 0, { look: [30, 31] }],
    [638, 'jar', 'top', 0, { look: [34, 35] }],
    [722, 'basket', 0, 0, { look: [42, 43] }],
  ],
  waves: [
    { ...hide(['runner', 'grunt'], 164), at: 136, from: 'right', standing: [['knife', 230]] },
    {
      kinds: ['runner'],
      at: 400,
      from: 'left',
      standing: [
        ['hauler', 484, 0],
        ['sling', 440],
        ['roller', 632],
      ],
    },
    {
      kinds: ['knife', 'grunt'],
      at: 560,
      from: 'left',
      standing: [['runner', 624, 0]],
      fromNormal: { standing: [['hauler', 566]] },
    },
    { ...hide(['runner'], 800), at: 690 },
    // from both ends: the bulwarks out of the hall, the hauler and the knife up the stair, on a screen that ends
    // short of the last tower, which nobody fights before
    {
      kinds: ['shield', 'hauler', 'shield', 'knife'],
      at: 710,
      lockAt: 599,
      // no further on: there he shot from under the buttons of a phone
      fromNormal: { standing: [['sentry', 820]] },
    },
  ],
};
