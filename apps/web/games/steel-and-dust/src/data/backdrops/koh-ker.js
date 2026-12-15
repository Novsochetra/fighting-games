import { KOH_KER_DECKS, KOH_KER_DRESS } from './koh-ker-dress.js';
import { KOH_KER_RIDES } from './koh-ker-rides.js';
import { KOH_KER_SCENES } from './koh-ker-scenes.js';

// `depthShade` only turns on the eased depth shade of auto-depth.js; its `depthMax` stops a third
// of the way to the kit's darkest tone, so a cave's deep ground still reads as its own stone
const autotileKit = (material, shading) => ({
  name: `kk-${material}`,
  file: `autotile/kit-auto-${material}`,
  autotile: true,
  depthShade: 0.16,
  depthMax: 0.32,
  ...shading,
});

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
  // each kit darkens with depth toward its own stone's darkest tone, never to a grey or blue block
  tileKits: [
    autotileKit('earth', { shade: 'earth', oddStones: true }),
    autotileKit('laterite', { shade: 'laterite', oddStones: true }),
    autotileKit('sandstone', { shade: 'sandstone', oddStones: true }),
    autotileKit('upper', { shade: 'upper', oddStones: true }),
    autotileKit('summit', { shade: 'summit', oddStones: true }),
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
