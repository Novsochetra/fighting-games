import { KOH_KER_DECKS, KOH_KER_DRESS } from './koh-ker-dress.js';
import { KOH_KER_RIDES } from './koh-ker-rides.js';
import { KOH_KER_SCENES } from './koh-ker-scenes.js';

// the jungle pyramid under a building storm: the cart road through the outer ruins in a green-gold
// morning, the moat and the Red Gate in late morning, the lower tiers at midday level with the
// treetops, the bare upper tiers under the storm wall, and the summit under the raiders' crane.
// Every zone lays its ground from its own tile kit, its deep courses darkened toward teal shade
export const KOH_KER = {
  folder: 'koh-ker',
  groundTop: 0,
  crossSection: false,
  layers: [],
  scenes: KOH_KER_SCENES,
  // each kit darkens course by course toward its own material's shade, never to a blue block
  tileKits: [
    { name: 'kk-road', depthShade: 0.08, depthMax: 0.32, deepFrom: 'neighbours', shade: 'earth' },
    {
      name: 'kk-moat',
      depthShade: 0.08,
      depthMax: 0.32,
      deepFrom: 'neighbours',
      shade: 'laterite',
    },
    { name: 'kk-tier', depthShade: 0.12, depthMax: 0.45, deepFrom: 'neighbours', shade: 'honey' },
    {
      name: 'kk-top',
      depthShade: 0.1,
      depthMax: 0.4,
      deepFrom: 'neighbours',
      shade: 'slate',
      fillCourses: true,
    },
  ],
  // the torn tier's red laterite core and the looters' tunnel in it
  backTextures: ['back-core', 'back-tunnel'],
  // the storm's painted light (assets/backdrops/koh-ker/fx/), added onto the picture
  fx: [
    ...['fx-bolt-a', 'fx-bolt-b', 'fx-orb', 'fx-arc-a', 'fx-arc-b', 'fx-cloud', 'fx-crawl'],
    ...['fx-splash-a', 'fx-splash-b', 'fx-ring-a', 'fx-ring-b'],
  ],
  dress: KOH_KER_DRESS,
  decks: KOH_KER_DECKS,
  rides: KOH_KER_RIDES,
  ambient: [],
};
