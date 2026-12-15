import { KOH_RONG_DECKS, KOH_RONG_DRESS } from './koh-rong-dress.js';
import { KOH_RONG_FX } from './koh-rong-fx.js';
import { KOH_RONG_RIDES } from './koh-rong-rides.js';
import { KOH_RONG_SCENES } from './koh-rong-scenes.js';

export const KOH_RONG = {
  folder: 'koh-rong',
  groundTop: 0,
  crossSection: false,
  layers: [],
  scenes: KOH_RONG_SCENES,
  tileKits: [
    { name: 'kr-beach', depthShade: 0.1, depthMax: 0.4, fillCourses: true },
    { name: 'kr-village', depthShade: 0.12, depthMax: 0.45 },
    { name: 'kr-pier', depthShade: 0.12, depthMax: 0.45 },
    { name: 'kr-hill', pairs: true, depthShade: 0.1, depthMax: 0.4, fillCourses: true },
    // one tint the hull's whole depth: its runs stand at three heights, and a shade counted from
    // each run's own top stepped at their joints (round 4, row 23)
    // and a deck's top is its rail and wale (8 rows) over the hull's own strakes, so the strakes
    // run on at one row along every deck (round 6, row 11)
    { name: 'kr-ship', depthShade: 0, depthMax: 0, capRows: 8 },
  ],
  backTextures: ['back-grotto', 'back-sand'],
  dress: KOH_RONG_DRESS,
  decks: KOH_RONG_DECKS,
  rides: KOH_RONG_RIDES,
  fx: KOH_RONG_FX,
  ambient: [],
};
