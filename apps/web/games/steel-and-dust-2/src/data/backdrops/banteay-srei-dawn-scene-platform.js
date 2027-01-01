import {
  PLATFORM_AIR,
  PLATFORM_DARK,
  PLATFORM_DAYBREAK,
} from './banteay-srei-dawn-air-platform.js';
import { hungIn } from './banteay-srei-dawn-hung.js';

// as in its design, scene 12, whose first column lies this far into the zone
const DESIGN = 128;
const hung = hungIn('plat', { lead: -DESIGN });

// the far view goes on past its design's first column by this much
const TURNED = 176;
// the place its design was drawn at: where the towers stand over the dig
const SEEN = 356;

export const PLATFORM_SCENE = {
  plate: { name: 'plat-plate', parallax: 0.03, shiftX: -12 },
  layers: [
    hung('vista', 0.72, { left: -TURNED, seen: SEEN }),
    hung('kapok', 1, { left: -8, offsetY: 29, ride: false, stir: [[0, 0, 122, 96]] }),
    hung('temple', 1, { left: 0, ride: false }),
    hung('pit', 1, { left: 349, offsetY: 138, ride: false }),
  ],
  fronts: [],
  ambient: PLATFORM_AIR,
  afterBoss: PLATFORM_DARK,
  daybreak: PLATFORM_DAYBREAK,
  airBlend: 0,
};
