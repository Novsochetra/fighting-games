import { hideIn } from '../ambushes.js';
import { BEACH_DRESS } from './19-koh-rong-beach-dress.js';
import { CRAB_TELL, cover } from './19-koh-rong-life.js';

const hide = (kinds, at) => hideIn(kinds, { cover: at, tell: CRAB_TELL });

export const SUNSET_BEACH = {
  label: 'Sunset Beach',
  scene: 'beach',
  screens: 3,
  tiles: 'kr-beach',
  ground: [
    [-300, 0],
    // the dune: two treads stood back under the designer's `dune-slope` (286-320), so no block's
    // corner shows above the slope's face
    [304, 0],
    [304, 8],
    [320, 8],
    [320, 16],
    [560, 16],
    [560, 8],
    [576, 8],
    [576, -16],
    // the gully's far side climbs straight onto the boulders' foot, no lone block in it
    [640, -16],
    [640, 16],
    [672, 16],
    [672, 32],
    [720, 32],
    [720, 56],
    [752, 56],
    [752, 16],
    [1008, 16],
    [1008, 8],
    [1024, 8],
    [1024, 0],
    [1152, 0],
  ],
  // the tidepool gully's own back, a shaded sand bank, so it is not a pit open on the far beach
  backs: [[576, 640, 8, -16, 'back-sand']],
  platforms: [
    { at: 416, width: 32, top: 56, kind: 'tile', bare: true },
    { at: 800, width: 48, top: 56, kind: 'krSlab48' },
    { at: 896, width: 32, top: 56, kind: 'krSlab32' },
  ],
  covers: [
    [200, 'hide-boat', cover(82, 40, { stir: true, sprung: 'sprung-traps' })],
    [430, 'hide-hut', cover(64, 48, { stir: true, sprung: 'sprung-mat' })],
    [940, 'hide-boulder', cover(73, 44, { stir: true, sprung: 'sprung-sand' })],
  ],
  dress: BEACH_DRESS,
  breakables: [
    [100, 'crate'],
    [330, 'jar'],
    [372, 'basket'],
    [696, 'jar'],
    [736, 'basket', 'top'],
    [824, 'crate', 'top'],
    [1060, 'crate'],
  ],
  waves: [
    { ...hide(['assassin', 'knife', 'grunt', 'sling'], 200), at: 150 },
    { ...hide(['assassin', 'knife', 'scorpion', 'jackal'], 430), at: 380 },
    { ...hide(['assassin'], 940), at: 880 },
    { kinds: ['sentry', 'knife', 'scorpion', 'shield'], at: 880 },
  ],
};
