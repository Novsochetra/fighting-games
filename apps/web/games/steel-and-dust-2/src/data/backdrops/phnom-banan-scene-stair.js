import { STAIR_PLATE } from './phnom-banan-scene-cliff.js';
import { dayLayers } from './phnom-banan-scene-day.js';

const LEAD = 534;
const picture = dayLayers('st', LEAD);

// the forest stays whole outside to the line where the cave's own pictures begin, 1624 past the
// stair's foot: thinning out with the scene, it would hang over the open valley like smoke
const CAVE = 1624;
const comesIn = [-LEAD + 24, -LEAD + 80];
const STANDS = { fade: false, fadeIn: comesIn, within: [-Infinity, CAVE] };
const standing = (part, parallax, extra) => picture(part, parallax, { ...STANDS, ...extra });

// the summit is on the screen from the last landing only, its middle tower between the clock and
// the score as the camera stands at the zone's end
const SEEN = 800;
const TOWERS = { parallax: 0.66, at: 130 };

// the forest sinks as the heroes climb, the far trees most, and the gold plain opens over them
export const STAIR_SCENE = {
  plate: STAIR_PLATE,
  grade: { multiply: ['gold', 0.1], sun: ['goldRim', 0.08, 'left'] },
  layers: [
    standing('far', 0.14, { sinkY: 140 }),
    standing('mid', 0.32, { sinkY: 70, stir: [[402, 72, 214, 62]] }),
    dayLayers('stair', LEAD)('towers', TOWERS.parallax, {
      ...STANDS,
      shiftX: TOWERS.at + SEEN * TOWERS.parallax,
      order: 0.5,
    }),
    standing('near', 0.62, {
      sinkY: 40,
      stir: [
        [150, 18, 132, 72],
        [880, 86, 146, 70],
      ],
    }),
  ],
  fronts: [picture('front', 1.2)],
  ambient: [],
};
