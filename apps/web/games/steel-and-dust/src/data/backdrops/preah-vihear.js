import { PREAH_VIHEAR_DECKS, PREAH_VIHEAR_DRESS } from './preah-vihear-dress.js';
import { PREAH_VIHEAR_RIDES } from './preah-vihear-rides.js';
import { PREAH_VIHEAR_SCENES } from './preah-vihear-scenes.js';

// the mountain temple, always going up toward a sun on the right that sinks as the heroes climb:
// the forest at the cliff's foot in amber afternoon light, a basket up the cliff, the stairway of
// gates and the naga causeway in the golden hour, a scaffold up the great wall, and the edge at
// sunset over a sea of clouds. Every zone has its own far plate and its ground laid from its own
// tile kit; each kit's courses darken from the third down (`depthShade`)
export const PREAH_VIHEAR = {
  folder: 'preah-vihear',
  groundTop: 0,
  // every zone lays its ground from its own kit: there is no painted cross-section
  crossSection: false,
  layers: [],
  scenes: PREAH_VIHEAR_SCENES,
  tileKits: [
    { name: 'pv-foot', depthShade: 0.1, depthMax: 0.4, deepFrom: 'neighbours', fillCourses: true },
    {
      name: 'pv-stairs',
      depthShade: 0.1,
      depthMax: 0.4,
      deepFrom: 'neighbours',
      fillCourses: true,
    },
    { name: 'pv-cause', depthShade: 0.1, depthMax: 0.4, deepFrom: 'neighbours' },
    { name: 'pv-edge', depthShade: 0.1, depthMax: 0.4, deepFrom: 'neighbours' },
  ],
  dress: PREAH_VIHEAR_DRESS,
  decks: PREAH_VIHEAR_DECKS,
  rides: PREAH_VIHEAR_RIDES,
  ambient: [],
};
